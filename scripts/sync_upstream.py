"""发现上游技能和工程资料的增量变化，只生成候选报告，不更新注册表。"""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
import hashlib
from http.client import HTTPException
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from urllib.parse import quote

from fetch_skill import git, paths_for
from github_events import events
from query_catalog import ChineseParser, load

GUIDANCE = re.compile(
    r"(^|/)(AGENTS|CLAUDE|CHANGELOG|RELEASE[_-]?NOTES|rfcs?/.*|rfc(?:[-_].*)?)\.md$", re.I)
UTC = "%Y-%m-%dT%H:%M:%SZ"


def scan_scope(entries, source):
    tracked = {path for e in entries if e["tier"] != "excluded" for path in paths_for(e, source)}
    excluded = {e["path"].removesuffix("/SKILL.md") for e in entries if e["tier"] == "excluded"}
    registered = {e["path"] for e in entries}
    return tracked, excluded, registered


def changes(delta, scope, url, old, new):
    """Parse Git's NUL-delimited raw diff. Never check out or execute upstream files."""
    tracked, excluded, registered = scope
    paths = iter(delta.split(b"\0")[:-1])
    seen = set()
    for header in paths:
        _, mode, _, oid, status = header.decode().split()
        names = [next(paths).decode(errors="replace")]
        if status.startswith("R"):
            names.append(next(paths).decode(errors="replace"))
        if any(p == root or p.startswith(root + "/") for p in names for root in excluded):
            continue
        path = names[-1]
        skill = any(Path(p).name == "SKILL.md" for p in names)
        if skill and status == "A" and path not in registered:
            if mode not in ("100644", "100755"):
                continue
            label = "同内容副本" if oid in seen else "新技能候选"
            seen.add(oid)
        elif any(p == root or p.startswith(root + "/") for p in names for root in tracked):
            label = "已跟踪"
        elif skill:
            label = "技能变化"
        elif any(GUIDANCE.search(p) for p in names):
            label = "工程资料"
        else:
            continue
        revision = old if status == "D" else new
        link = f"{url}/blob/{revision}/{quote(path)}"
        yield "\t".join([label, status, *(json.dumps(p, ensure_ascii=False)[1:-1] for p in names), link])


def compare(repo, source, entries, state=None):
    url = f"https://github.com/{repo}"
    pin = source["revision"]
    previous = state or {}
    scope = scan_scope(entries, source)
    digest = hashlib.sha256(json.dumps([sorted(paths) for paths in scope]).encode()).hexdigest()
    # 新增跟踪路径可能在上次扫描前就已改变，旧范围的进度无法证明它已被检查。
    old = pin
    if previous.get("pin") == pin and previous.get("scope") == digest:
        old = previous.get("head", pin)
    if not isinstance(old, str) or not re.fullmatch("[0-9a-f]{40}", old):
        raise ValueError("扫描记录中的提交哈希无效")
    remote = url + ".git"
    new = git("ls-remote", "--exit-code", remote, "HEAD").decode().partition("\t")[0]
    if not re.fullmatch("[0-9a-f]{40}", new):
        raise ValueError("上游提交哈希无效")
    if new == old:
        report = f"{repo} unchanged 上游版本未变 {old}"
    else:
        with tempfile.TemporaryDirectory() as tmp:
            git("init", "--bare", "--quiet", cwd=tmp)
            git("fetch", "--quiet", "--depth=1", "--filter=blob:none", "--no-tags",
                remote, old, new, cwd=tmp)
            delta = git("diff", "--raw", "-z", "--no-abbrev", "--find-renames=100%",
                        "--no-ext-diff", "--no-textconv", old, new, cwd=tmp)
        rows = list(changes(delta, scope, url, old, new))
        status = f"review 待审阅 {len(rows)} 项" if rows else "no tracked changes 无相关变化"
        report = "\n".join([f"{repo} {status} {url}/compare/{old}...{new}", *rows])
    if state is not None:
        state.update(pin=pin, head=new, scope=digest)
    return report


def read_state(path):
    if not path or not path.exists():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("version") != 1 or not isinstance(data.get("repos"), dict):
        raise ValueError("不是 cstack 扫描记录，拒绝覆盖")
    for repo, progress in data["repos"].items():
        if not isinstance(progress, dict) or not all(isinstance(v, str) for v in progress.values()):
            raise ValueError(f"扫描记录无效：{repo}")
        if "since" in progress:
            datetime.strptime(progress["since"], UTC)
    return data["repos"]


def main():
    db = load()
    tracked = {repo: [] for repo in db["sources"]}
    for entry in db["entries"]:
        if entry["tier"] != "authored":
            tracked[entry["repo"]].append(entry)
    tracked = {repo: entries for repo, entries in tracked.items() if any(e["tier"] != "excluded" for e in entries)}
    parser = ChineseParser(description=__doc__)
    parser.add_choice("--repo", tracked, metavar="仓库", help="只检查指定仓库，例如 cursor/plugins")
    parser.add_argument("--state", type=Path, metavar="文件", help="保存扫描进度，下次从各来源上次成功的位置继续")
    parser.add_argument("--events", action="store_true", help="同时读取 GitHub 的 PR、Issue、RFC 和 Release")
    args = parser.parse_args()
    state = read_state(args.state)
    now = datetime.now(timezone.utc).replace(microsecond=0)
    start = (now - timedelta(days=7)).strftime(UTC)
    end = now.strftime(UTC)
    repos = [args.repo] if args.repo else sorted(tracked)
    scope = "Git + GitHub 动态" if args.events else "仅 Git"
    print(f"cstack 上游候选报告 · {end} · {len(repos)} 个仓库 · {scope}")
    print("A 新增 / M 修改 / D 删除 / R100 内容相同的迁移 / T 类型变化。候选需人工核实。")
    if args.events:
        print("GitHub 动态按标题及标签初筛，包含 PR、Issue、RFC 和最近 100 个 Release 中的新发布。")
    failed = 0
    reviews = 0
    with ThreadPoolExecutor(max_workers=4) as pool:
        jobs = {repo: pool.submit(compare, repo, db["sources"][repo], tracked[repo],
                                  state.setdefault(repo, {})) for repo in repos}
        for repo, job in jobs.items():
            try:
                report = job.result()
                print(report)
                reviews += report.count("\n")
            except (OSError, ValueError, subprocess.SubprocessError) as exc:
                failed += 1
                print(f"{repo} unavailable Git 检查失败：{exc}")
            if args.events:
                progress = state[repo]
                since = progress.setdefault("since", start)
                try:
                    rows = events(repo, since, end)
                except (OSError, HTTPException, ValueError, KeyError) as exc:
                    failed += 1
                    print(f"{repo} unavailable GitHub 动态检查失败：{exc}")
                else:
                    if rows:
                        print(f"{repo} GitHub 动态 ({since}, {end}]，{len(rows)} 条")
                    for row in rows:
                        print(row)
                    reviews += len(rows)
                    progress["since"] = end
    print(f"共 {reviews} 条待审阅记录，{failed} 项检查失败。", flush=True)
    if args.state:
        args.state.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=args.state.parent) as tmp:
            staged = Path(tmp) / "state.json"
            staged.write_text(json.dumps({"version": 1, "repos": state}, sort_keys=True) + "\n", encoding="utf-8")
            staged.replace(args.state)
    return int(bool(failed))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, KeyError, ValueError) as exc:
        sys.exit(f"上游扫描失败：{exc}")
