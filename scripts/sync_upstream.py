"""比较上游默认分支与锁定版本中的文件变化。只生成报告，不修改代码或注册表。"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import sys
import tempfile

from fetch_skill import git
from query_catalog import ChineseParser, load


def compare(repo, source, entries):
    url = f"https://github.com/{repo}"
    old = source["revision"]
    remote = url + ".git"
    new = git("ls-remote", "--exit-code", remote, "HEAD").decode().split()[0]
    if new == old:
        return f"{repo} unchanged 上游版本未变 {old}"
    paths = {source.get("bundle", str(Path(e["path"]).parent))
             if e["tier"] == "on_demand" else e["path"] for e in entries}
    with tempfile.TemporaryDirectory() as tmp:
        git("init", "--bare", "--quiet", cwd=tmp)
        git("fetch", "--quiet", "--depth=1", "--filter=blob:none", "--no-tags",
            remote, old, new, cwd=tmp)
        delta = git("diff", "--no-renames", "--name-status", old, new, "--", *sorted(paths), cwd=tmp)
    status = "review 需要审阅" if delta else "no tracked changes 跟踪的文件未变"
    return f"{repo} {status} {url}/compare/{old}...{new}\n{delta.decode()}".rstrip()


def main():
    db = load()
    tracked = {}
    for e in db["entries"]:
        if e["tier"] in ("on_demand", "reference_or_sanitize"):
            tracked.setdefault(e["repo"], []).append(e)
    parser = ChineseParser(description=__doc__)
    parser.add_choice("--repo", tracked, metavar="仓库",
                      help="只检查指定仓库，例如 cursor/plugins。省略时检查全部跟踪来源")
    args = parser.parse_args()
    failed = False
    with ThreadPoolExecutor(max_workers=4) as pool:
        jobs = {r: pool.submit(compare, r, db["sources"][r], tracked[r])
                for r in ([args.repo] if args.repo else sorted(tracked))}
        for repo, job in jobs.items():
            try:
                print(job.result())
            except (OSError, subprocess.SubprocessError) as exc:
                failed = True
                print(f"{repo} unavailable 无法检查上游：{exc}", file=sys.stderr)
    return int(failed)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, KeyError, ValueError) as exc:
        sys.exit(f"读取注册表失败：{exc}")
