"""离线检查技能目录、任务匹配、客户端安装和排除规则。"""
from contextlib import redirect_stdout
from http.client import IncompleteRead
from io import StringIO
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from unittest.mock import patch

from fetch_skill import git, install
from query_catalog import ROOT, load, route
from setup_cstack import CLIENTS, setup
from github_events import events
from shortlist_upstream import shortlist
from sync_upstream import compare, main as scan, read_state


def check_upstream(tmp):
    """Exercise the real Git path against two local revisions, including a reference-only edit."""
    source = tmp / "upstream"
    source.mkdir()
    entry = {"id": "test-skill", "repo": "local/check", "path": "skill/SKILL.md", "tier": "on_demand",
             "include": ["docs/reference.md", "peer"]}
    git("init", "--quiet", cwd=source)
    git("config", "uploadpack.allowFilter", "true", cwd=source)
    git("config", "uploadpack.allowAnySHA1InWant", "true", cwd=source)
    folder = source / "skill"
    folder.mkdir()
    (folder / "SKILL.md").write_text("[doc](../docs/reference.md) [peer](../peer/SKILL.md)")
    (source / "docs").mkdir()
    (source / "peer").mkdir()
    (source / "peer/SKILL.md").write_text("---\nname: peer\ndisable-model-invocation: true\n---\n")
    revisions = []
    for version in ("old", "new"):
        (source / "docs/reference.md").write_text(version)
        for name, content in (("moved" if version == "new" else "original", "same"),
                              ("updated", version), ("ignored", version)):
            file = source / ".agents/skills" / name / "SKILL.md"
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(content)
        if version == "old":
            (source / "docs/SKILL.md").write_text("removed")
        else:
            (source / ".agents/skills/original/SKILL.md").unlink()
            (source / "docs/SKILL.md").unlink()
            (source / "nested/.claude/skills/new").mkdir(parents=True)
            (source / "nested/.claude/skills/new/SKILL.md").write_text("discovered")
            (source / "docs/copy").mkdir()
            (source / "docs/copy/SKILL.md").write_text("discovered")
            (source / "docs/RFC-1.md").write_text("proposal")
            (source / "unrelated.txt").write_text("noise")
        git("add", "-A", cwd=source)
        git("-c", "user.name=cstack", "-c", "user.email=test@example.org", "commit",
            "--no-gpg-sign", "--quiet", "-m", version, cwd=source)
        revisions.append({"revision": git("rev-parse", "HEAD", cwd=source).decode().strip()})
    with patch.dict(os.environ, GIT_ALLOW_PROTOCOL="file", GIT_CONFIG_COUNT="1",
                    GIT_CONFIG_KEY_0=f"url.{source.as_uri()}.insteadOf",
                    GIT_CONFIG_VALUE_0="https://github.com/local/check.git"):
        blocked = {"tier": "excluded", "path": ".agents/skills/ignored/SKILL.md"}
        progress = {}
        report = compare(entry["repo"], revisions[0], [entry, blocked], progress)
        if "M\tdocs/reference.md" not in report:
            sys.exit("未检测到引用文件的变化")
        for change in ("A\tnested/.claude/skills/new/SKILL.md", "D\tdocs/SKILL.md",
                       "M\t.agents/skills/updated/SKILL.md", "A\tdocs/RFC-1.md",
                       "R100\t.agents/skills/original/SKILL.md\t.agents/skills/moved/SKILL.md"):
            if change not in report:
                sys.exit(f"遗漏上游变化：{change}")
        if "ignored/" in report or "unrelated.txt" in report:
            sys.exit("上游报告包含排除项或无关文件")
        if report.count("新技能候选") != 1 or report.count("同内容副本") != 1:
            sys.exit("相同内容的新技能未归组")
        git_rows = report.splitlines()[1:]
        digest = shortlist(git_rows + [f"共 {len(git_rows)} 条待审阅记录，0 项检查失败。"])
        if digest.count("新技能候选") != 1 or "同内容副本" in digest or "docs/RFC-1.md" not in digest:
            sys.exit("精选遗漏新技能或 RFC，或重复收录相同内容")
        reordered = dict(entry, include=list(reversed(entry["include"])))
        if progress["head"] != revisions[1]["revision"] or " unchanged " not in compare(
                entry["repo"], revisions[0], [blocked, reordered], progress):
            sys.exit("增量检查重复报告旧变化")
        narrow = dict(entry, include=["peer"])
        if "docs/reference.md" in compare(entry["repo"], revisions[0], [narrow, blocked], progress):
            sys.exit("减少跟踪范围后仍报告旧依赖")
        if "M\tdocs/reference.md" not in compare(entry["repo"], revisions[0], [entry, blocked], progress):
            sys.exit("上游 HEAD 未变时漏报新增依赖的变化")
        if "M\t.agents/skills/ignored/SKILL.md" not in compare(entry["repo"], revisions[0], [entry], progress):
            sys.exit("取消排除后未重新检查对应路径")
        paths = [install(entry, rev, tmp / "cache") for rev in revisions]
        if [p.parents[1].joinpath("docs/reference.md").read_text() for p in paths] != ["old", "new"]:
            sys.exit("不同提交版本的缓存未隔离")
        path = paths[-1]
        peer = path.parents[1] / "peer/SKILL.md"
        manual = dict(entry, path="peer/SKILL.md", include=["skill", "docs/reference.md"])
        with patch.dict(os.environ, GIT_ALLOW_PROTOCOL=""):
            install(entry, revisions[-1], tmp / "cache")
            try:
                install(manual, revisions[-1], tmp / "cache")
            except ValueError as exc:
                if "显式调用" not in str(exc):
                    raise
            else:
                sys.exit("未识别上游显式调用限制")
            if install(manual, revisions[-1], tmp / "cache", explicit=True) != peer:
                sys.exit("显式调用未返回正确的入口")
        for include, missing in [(["docs/missing.md"], "docs/missing.md"), (["peer"], "../docs/reference.md")]:
            try:
                install(dict(entry, include=include), revisions[-1], tmp / "cache")
            except ValueError as exc:
                if missing not in str(exc):
                    raise
            else:
                sys.exit("引用缺失时仍报告安装成功")
        for file in (peer, path):
            original = file.read_bytes()
            for content in (b"", b"X" * len(original), None):
                if content is None:
                    file.unlink()
                else:
                    file.write_bytes(content)
                install(entry, revisions[-1], tmp / "cache")
                if file.read_bytes() != original:
                    sys.exit(f"未修复损坏或缺失的缓存文件 {file}")


def check_events():
    start, end = "2026-01-01T00:00:00Z", "2026-01-08T00:00:00Z"
    issue = dict(number=1, title="训练卡死", labels=[], state="open", updated_at=end)
    pr = dict(issue, number=2, title="fix", labels=[{"name": "performance"}],
              state="closed", pull_request={"merged_at": end})
    rfc = dict(issue, number=3, title="[RFC] Design")
    incident = dict(issue, number=6, title="故障复盘")
    release = dict(tag_name="v2", draft=False, prerelease=False, published_at=end)
    pages = [([issue, pr], True), ([pr, rfc, dict(issue, number=4, title="typo"),
                                  dict(issue, number=5, updated_at=start), incident], False),
             ([release, dict(release, tag_name="hidden", draft=True)], False)]
    with patch("github_events.page", side_effect=pages):
        rows = events("local/check", start, end)
    if [r.split("\t")[0] for r in rows] != ["Issue open", "PR merged", "RFC/Issue open", "Issue open", "Release 正式版"]:
        sys.exit("GitHub 动态筛选、分页或去重错误")
    digest = shortlist(rows + ["共 5 条待审阅记录，0 项检查失败。"])
    if "精选 2 条" not in digest or rows[2] not in digest or rows[3] not in digest:
        sys.exit("精选未保留故障复盘、开放 RFC 或其来源")


def check_shortlist():
    def pr(repo, number, title, state="merged"):
        return f'PR {state}\t2026-01-01T00:00:00Z\t"{title}"\thttps://github.com/local/{repo}/pull/{number}'

    rows = [pr("a", 1, "Perf 2x"), pr("a", 2, r" PERF\t 2x "), pr("b", 1, "Perf 25%"),
            pr("b", 1, "Perf 2x"), pr("a", 3, "修复精度回归"), pr("a", 4, "Fix deadlock"),
            pr("a", 5, "Redesign scheduler"), pr("b", 2, "Fix rounding"),
            pr("c", 1, "Perf 4x", "open"), pr("c", 2, "Fix hang", "closed")]
    footer = "共 10 条待审阅记录，0 项检查失败。"
    result = shortlist(rows + [footer])
    if result != shortlist(rows[::-1] + [footer]) or "精选 5 条" not in result or result.count("/local/a/") != 3:
        sys.exit("精选排序、同仓去重、跨仓保留或仓库上限错误")
    if result.count("性能优化") != 2 or rows[7] not in result or "PR open" in result or "PR closed" in result:
        sys.exit("精选未正确处理重复 PR、正确性修复或未合并 PR")
    many = [pr(i, 1, "性能提升2倍") for i in range(9)]
    if "精选 6 条" not in shortlist(many + ["共 9 条待审阅记录，0 项检查失败。"]):
        sys.exit("单一主题超过精选上限")
    try:
        shortlist(rows[:-1] + [footer])
    except ValueError:
        pass
    else:
        sys.exit("接受了条数不符的上游报告")


def check_interrupted_response(tmp):
    repos = ("local/a", "local/b", "local/c")
    pin = "a" * 40
    db = {"sources": {r: {"revision": pin} for r in repos},
          "entries": [dict(repo=r, tier="on_demand", path="skill/SKILL.md") for r in repos]}
    state = tmp / "scan.json"
    since = "2026-01-01T00:00:00Z"
    state.write_text(json.dumps({"version": 1, "repos": {repos[1]: {"since": since}}}))
    output = StringIO()
    with patch.object(sys, "argv", ["sync_upstream", "--state", str(state), "--events"]), \
            patch("sync_upstream.load", return_value=db), \
            patch("sync_upstream.git", return_value=f"{pin}\tHEAD\n".encode()), \
            patch("sync_upstream.events", side_effect=[[], IncompleteRead(b""), []]), redirect_stdout(output):
        code = scan()
    progress = read_state(state)
    if code != 1 or "local/b unavailable" not in output.getvalue():
        sys.exit("响应中断未报告对应仓库失败")
    if "1 项检查失败。 精选 0 条" not in shortlist(output.getvalue().splitlines()):
        sys.exit("精选未保留扫描失败数")
    if (progress[repos[1]]["since"] != since or progress[repos[1]]["head"] != pin
            or any(progress[r]["since"] <= since for r in (repos[0], repos[2]))):
        sys.exit("响应中断影响其他进度或错误推进了失败仓库的扫描起点")


def main():
    cli = [sys.executable, str(ROOT / "scripts/query_catalog.py")]
    subprocess.run(cli + ["--check-consistency"], check=True)
    db = load()
    check_events()
    check_shortlist()
    cases = json.loads((ROOT / "evals/routing.json").read_text(encoding="utf-8"))
    for task, expected in cases.items():
        results = route(db["entries"], task)
        actual = results[0]["id"] if results else None
        if actual != expected:
            sys.exit(f"任务「{task}」预期匹配 {expected}，实际匹配 {actual}")
    combined = route(db["entries"], "吞吐下降，需要分析 torch profiler", "cursor/plugins")
    if [e["id"] for e in combined] != ["pstack-playbook-perf-issue", "performance-analysis",
                                       "llm-torch-profiler-analysis"]:
        sys.exit("跨领域任务的候选顺序不符合预期")
    guides = [e for e in db["entries"] if e.get("type") in ("playbook", "principles")]
    title_checks = 0
    for guide in guides:
        page = ROOT / guide["path"]
        body = page.read_text(encoding="utf-8")
        if not body.startswith("# ") or guide["id"] not in cases.values():
            sys.exit(f"缺少内容或路由用例：{page}")
        for title in {body.splitlines()[0][2:].strip(), guide["summary"].split(" / ")[0]}:
            matches = route(db["entries"], title)
            if not matches or matches[0]["id"] != guide["id"]:
                sys.exit(f"中文标题「{title}」未优先匹配 {guide['id']}")
            title_checks += 1
        for link in re.findall(r"\]\(([^)]+\.md)\)", body):
            if not (page.parent / link).is_file():
                sys.exit(f"本地引用失效：{page} → {link}")
    repos = ("vllm-project/vllm", "NVIDIA/TensorRT-LLM")
    for repo in repos:
        matches = route(db["entries"], "优化 Triton kernel", repo)
        if not matches or matches[0]["repo"] != repo:
            sys.exit(f"未按仓库匹配 Triton 算子技能：{repo}")
    for e in db["entries"]:
        if e.get("invocation") == "user" and route([e], e["id"]):
            sys.exit(f"仅限用户点名的条目进入自动路由：{e['id']}")
    for key in ("debug-training-logs", "pstack-tdd", "handoff"):
        blocked = subprocess.run(cli + ["--install", key], capture_output=True,
                                 env=dict(os.environ, GIT_ALLOW_PROTOCOL=""))
        if not blocked.returncode or b"--explicit" not in blocked.stderr:
            sys.exit(f"未阻止隐式安装：{key}")
    for key in ("wechat-scroll-ocr", "dcp-resume", "../other", "checkpoint-recovery", "infra-principles"):
        blocked = subprocess.run(cli + ["--install", key, "--explicit"], capture_output=True)
        if blocked.returncode != 2 or b"on_demand" not in blocked.stderr:
            sys.exit(f"未按预期拒绝下载 {key}")

    with tempfile.TemporaryDirectory() as tmp:
        project = Path(tmp)
        check_interrupted_response(project)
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
    print(f"验证通过，共 {len(cases) + 1 + len(repos)} 个路由用例，{title_checks} 项中文标题检查，入口元数据共 {size} 字节")


if __name__ == "__main__":
    main()
