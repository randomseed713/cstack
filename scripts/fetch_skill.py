"""Materialize only the pinned Git paths, outside client discovery directories."""
import os
from pathlib import Path
import subprocess
import tempfile


def git(*args, cwd=None, data=None):
    # A caller may be a Git hook. Never reuse its working tree, index or object store.
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0")
    for key in ("GIT_DIR", "GIT_COMMON_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE",
                "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES"):
        env.pop(key, None)
    return subprocess.run(
        ["git", "-c", "core.hooksPath=/dev/null", *args], cwd=cwd, input=data,
        stdout=subprocess.PIPE, check=True, timeout=120, env=env,
    ).stdout


def install(entry, source, cache):
    if entry["tier"] != "on_demand":
        raise ValueError("只能下载按需条目（on_demand）")
    repo, sha = entry["repo"], source["revision"]
    root = source.get("bundle", str(Path(entry["path"]).parent))
    dest = cache / repo / sha / root
    target = cache / repo / sha / entry["path"]
    if not target.is_file():
        dest.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
            git("init", "--quiet", "--bare", cwd=tmp)
            git("remote", "add", "origin", f"https://github.com/{repo}.git", cwd=tmp)
            git("fetch", "--quiet", "--depth=1", "--no-tags", "--filter=blob:none",
                "origin", sha, cwd=tmp)
            listing = git("ls-tree", "-rz", sha, "--", root, cwd=tmp)
            files = {}
            for row in listing.split(b"\0")[:-1]:
                info, path = row.split(b"\t", 1)
                mode, kind, oid = info.split()
                if kind != b"blob" or mode not in (b"100644", b"100755"):
                    raise ValueError(f"不支持软链接或子模块：{os.fsdecode(path)}")
                files[path.decode()] = oid
            if entry["path"] not in files:
                raise ValueError(f"提交 {sha} 中找不到 {entry['path']}")
            # Fetch all needed objects in one round trip, not one request per file.
            git("fetch", "--quiet", "--no-tags", "--no-write-fetch-head", "--stdin",
                "origin", cwd=tmp, data=b"\n".join(set(files.values())) + b"\n")
            out = Path(tmp) / "out"
            out.mkdir()
            git("--work-tree=" + str(out), "restore", "--source=" + sha,
                "--worktree", "--", root, cwd=tmp)
            if not (out / entry["path"]).is_file():
                raise ValueError(f"检出后找不到入口文件 {entry['path']}")
            (out / root).rename(dest)
    return target
