"""离线检查技能目录、任务匹配、客户端安装和排除规则。"""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from unittest.mock import patch

from fetch_skill import git, install
from query_catalog import ROOT, load, route
from setup_cstack import CLIENTS, setup
from sync_upstream import compare


def check_upstream(tmp):
    """Exercise the real Git path against two local revisions, including a reference-only edit."""
    source = tmp / "upstream"
    source.mkdir()
    entry = {"repo": "local/check", "path": "skill/SKILL.md", "tier": "on_demand"}
    git("init", "--quiet", cwd=source)
    git("config", "uploadpack.allowFilter", "true", cwd=source)
    git("config", "uploadpack.allowAnySHA1InWant", "true", cwd=source)
    folder = source / "skill"
    folder.mkdir()
    (folder / "SKILL.md").write_text("constant")
    revisions = []
    for version in ("old", "new"):
        (folder / "reference").write_text(version)
        git("add", "skill", cwd=source)
        git("-c", "user.name=cstack", "-c", "user.email=test@example.org", "commit",
            "--no-gpg-sign", "--quiet", "-m", version, cwd=source)
        revisions.append({"revision": git("rev-parse", "HEAD", cwd=source).decode().strip()})
    with patch.dict(os.environ, GIT_ALLOW_PROTOCOL="file", GIT_CONFIG_COUNT="1",
                    GIT_CONFIG_KEY_0=f"url.{source.as_uri()}.insteadOf",
                    GIT_CONFIG_VALUE_0="https://github.com/local/check.git"):
        report = compare(entry["repo"], revisions[0], [entry])
        if "M\tskill/reference" not in report:
            sys.exit("未检测到引用文件的变化")
        paths = [install(entry, rev, tmp / "cache") for rev in revisions]
        if [p.with_name("reference").read_text() for p in paths] != ["old", "new"]:
            sys.exit("不同提交版本的缓存未隔离")


def main():
    cli = [sys.executable, str(ROOT / "scripts/query_catalog.py")]
    subprocess.run(cli + ["--check-consistency"], check=True)
    db = load()
    cases = json.loads((ROOT / "evals/routing.json").read_text(encoding="utf-8"))
    for task, expected in cases.items():
        results = route(db["entries"], task)
        actual = results[0]["id"] if results else None
        if actual != expected:
            sys.exit(f"任务「{task}」预期匹配 {expected}，实际匹配 {actual}")
    combined = route(db["entries"], "吞吐下降，需要分析 torch profiler", "cursor/plugins")
    if [e["id"] for e in combined] != ["pstack-playbook-perf-issue", "llm-torch-profiler-analysis"]:
        sys.exit("跨领域任务的候选顺序不符合预期")
    for key in ("wechat-scroll-ocr", "dcp-resume", "../other"):
        blocked = subprocess.run(cli + ["--install", key], capture_output=True)
        if blocked.returncode != 2 or b"on_demand" not in blocked.stderr:
            sys.exit(f"未按预期拒绝下载 {key}")

    with tempfile.TemporaryDirectory() as tmp:
        project = Path(tmp)
        check_upstream(project)
        for client in CLIENTS:
            setup(project, client)
            setup(project, client, check=True)
        files = sorted(project.glob(".agents/skills/*/SKILL.md"))
        # Byte-level bound for the discovery list, excluding client-specific wrappers.
        manifest = ""
        for path in files:
            text = path.read_text(encoding="utf-8")
            front = text.split("---", 2)[1]
            description = front.partition("description: ")[2]
            if (f"name: {path.parent.name}\n" not in front or "{{CSTACK}}" in text
                    or not any("一" <= char <= "鿿" for char in description)):
                sys.exit(f"入口名称、路径或中文描述有误：{path}")
            manifest += f"{front} {path}\n"
        size = len(manifest.encode())
        if len(files) != 3 or size > 2500:
            sys.exit(f"入口数量或大小不符合预期，共 {len(files)} 个入口，{size} 字节")
        setup(project, "codex", remove=True)
        if any(p.exists() for p in files):
            sys.exit("卸载后仍有残留入口")
        files[-1].parent.mkdir()
        files[-1].write_bytes(b"local edit")
        for remove in (False, True):
            try:
                setup(project, "codex", remove=remove)
            except ValueError:
                if files[0].exists() or files[-1].read_bytes() != b"local edit":
                    sys.exit("出现部分安装或覆盖了用户文件")
            else:
                sys.exit("遇到文件冲突时未停止操作")
    print(f"验证通过，共 {len(cases) + 1} 个路由用例，入口元数据共 {size} 字节")


if __name__ == "__main__":
    main()
