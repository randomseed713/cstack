"""Materialize only the pinned Git paths, outside client discovery directories."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
from urllib.parse import unquote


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


def paths_for(entry, source):
    if entry["tier"] != "on_demand":
        return [entry["path"]]
    root = source.get("bundle", str(Path(entry["path"]).parent))
    return sorted({root, *entry.get("include", [])})


def verify(folder, target, expected):
    """Compare every cached file (including references) with the pinned Git blob IDs."""
    if not expected or target not in expected or not folder.is_dir() or folder.is_symlink():
        return False
    seen = set()
    for path in folder.rglob("*"):
        if path.is_symlink():
            return False
        if path.is_dir():
            continue
        name = path.relative_to(folder).as_posix()
        if name not in expected or not path.is_file():
            return False
        data = path.read_bytes()
        digest = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
        if digest != expected[name] or (name == target and not data.strip()):
            return False
        seen.add(name)
    return seen == expected.keys()


def check_entry(root, entry, explicit):
    path = root / entry["path"]
    body = path.read_text(encoding="utf-8")
    for link in re.findall(r"\]\((\.\./[^)\s]+)\)", body):
        ref = (path.parent / unquote(link.split("#", 1)[0])).resolve()
        if not ref.is_relative_to(root.resolve()) or not ref.exists():
            raise ValueError(f"{entry['id']} 缺少相对引用 {link}，请检查 include")
    if explicit or path.name != "SKILL.md":
        return
    front = body.split("---", 2)
    policy = path.parent / "agents/openai.yaml"
    if ((len(front) == 3 and re.search(r"(?im)^disable-model-invocation:\s*['\"]?true\b", front[1]))
            or (policy.is_file() and re.search(r"(?im)^\s*allow_implicit_invocation:\s*false\b",
                                               policy.read_text(encoding="utf-8")))):
        raise ValueError("上游要求用户显式调用，请核对注册表的 invocation 设置")


def install(entry, source, cache, *, explicit=False):
    if entry["tier"] != "on_demand":
        raise ValueError("只能下载按需条目（on_demand）")
    repo, sha = entry["repo"], source["revision"]
    if entry.get("invocation") == "user" and not explicit:
        raise ValueError("此技能仅限用户点名调用，确认后使用 --explicit")
    paths = paths_for(entry, source)
    # Isolate different dependency selections, sharing identical bundles.
    key = hashlib.sha256("\0".join(paths).encode()).hexdigest()
    dest = cache / repo / sha / key
    target = dest / "files" / entry["path"]
    for directory in (dest, *dest.parents):
        if directory.is_symlink():
            raise ValueError(f"缓存目录不能是软链接：{directory}")
        if directory == cache:
            break
    manifest = dest / "blobs.json"
    if manifest.is_file() and not manifest.is_symlink():
        try:
            expected = json.loads(manifest.read_bytes())
        except ValueError:
            expected = None
        if isinstance(expected, dict) and verify(dest / "files", entry["path"], expected):
            check_entry(dest / "files", entry, explicit)
            return target

    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        stage = Path(tmp) / "stage"
        out = stage / "files"
        out.mkdir(parents=True)
        git("init", "--quiet", "--bare", cwd=tmp)
        git("remote", "add", "origin", f"https://github.com/{repo}.git", cwd=tmp)
        git("fetch", "--quiet", "--depth=1", "--no-tags", "--filter=blob:none",
            "origin", sha, cwd=tmp)
        listing = git("ls-tree", "-rz", sha, "--", *paths, cwd=tmp)
        files = {}
        for row in listing.split(b"\0")[:-1]:
            info, path = row.split(b"\t", 1)
            mode, kind, oid = info.split()
            if kind != b"blob" or mode not in (b"100644", b"100755"):
                raise ValueError(f"不支持软链接或子模块：{os.fsdecode(path)}")
            files[path.decode()] = oid
        for required in [entry["path"], *paths]:
            if required not in files and not any(p.startswith(required + "/") for p in files):
                raise ValueError(f"提交 {sha} 中找不到 {required}")
        # Fetch all needed objects in one round trip, not one request per file.
        git("fetch", "--quiet", "--no-tags", "--no-write-fetch-head", "--stdin",
            "origin", cwd=tmp, data=b"\n".join(set(files.values())) + b"\n")
        git("-c", "core.autocrlf=false", "--work-tree=" + str(out), "restore",
            "--source=" + sha, "--worktree", "--", *paths, cwd=tmp)
        expected = {name: oid.decode() for name, oid in files.items()}
        if not verify(out, entry["path"], expected):
            raise ValueError(f"检出内容与锁定版本不符：{repo} {sha}")
        check_entry(out, entry, explicit)
        (stage / "blobs.json").write_text(json.dumps(expected), encoding="utf-8")
        backup = stage.parent / "previous"
        if dest.exists():
            dest.rename(backup)
        try:
            stage.rename(dest)
        except OSError:
            if backup.exists() and not dest.exists():
                backup.rename(dest)
            raise
    return target
