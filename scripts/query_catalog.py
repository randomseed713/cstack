"""按任务或关键词查询本地技能目录。只有 --install 会下载文件。"""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys

from fetch_skill import install, paths_for

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "catalog/skills-registry.yaml"
TIERS = {"authored": "本地自研", "on_demand": "按需加载",
         "reference_or_sanitize": "仅供参考", "excluded": "禁止安装"}
LOCAL = "randomseed713/cstack"
LOCAL_PATHS = {"skill": "skills/{}/SKILL.md", "playbook": "playbooks/{}.md", "principles": "principles/{}.md"}


class ChineseParser(argparse.ArgumentParser):
    def __init__(self, **kwargs):
        super().__init__(add_help=False, **kwargs)
        self.add_argument("-h", "--help", action="help", help="显示帮助并退出")

    def format_help(self):
        return (super().format_help().replace("usage: ", "用法　", 1)
                .replace("positional arguments:", "位置参数")
                .replace("optional arguments:", "选项").replace("options:", "选项"))

    def add_choice(self, flag, choices, **kwargs):
        def check(value):
            if value not in choices:
                self.error(f"{flag} 不支持「{value}」。{kwargs['help']}")
            return value
        self.add_argument(flag, type=check, **kwargs)

    def error(self, message):
        self.exit(2, f"{self.prog} 参数错误，运行 --help 查看用法。\n{message}\n")


def valid_path(path):
    return (isinstance(path, str) and re.fullmatch(r"[\w./-]+", path)
            and all(p.lower() not in ("", ".", "..", ".git") and not p.startswith("-")
                    for p in path.split("/")))


def is_entrypoint(entry):
    return entry["tier"] == "authored" and entry.get("type", "skill") == "skill"


def validate(db):
    entries, sources = db["entries"], db["sources"]
    ids = set()
    for repo, src in sources.items():
        if not re.fullmatch(r"[\w-]+/[\w.-]+", repo) or repo.split("/")[1] in (".", ".."):
            raise ValueError(f"仓库名称无效：{repo}")
        if not re.fullmatch("[0-9a-f]{40}", src["revision"]):
            raise ValueError(f"请为 {repo} 指定完整的 Git 提交哈希")
        if "bundle" in src and not re.fullmatch(r"[\w-]+", src["bundle"]):
            raise ValueError(f"{repo} 的打包目录无效")
    excluded = [(e["repo"].casefold(), e["path"]) for e in entries if e["tier"] == "excluded"]
    for e in entries:
        key, repo, path, tier = e["id"], e["repo"], e["path"], e["tier"]
        if key in ids or not re.fullmatch(r"[\w.-]+", key):
            raise ValueError(f"条目 ID 无效或重复：{key}")
        ids.add(key)
        if (tier not in TIERS or e["category"] not in db["domains"] or not e["summary"]
                or not valid_path(path)):
            raise ValueError(f"目录条目无效：{key}")
        if repo.casefold() == "irg1008/cstack" and tier != "excluded":
            raise ValueError(f"禁止使用已排除的仓库 {repo}")
        for field in ("terms", "context"):
            phrases = e.get(field, [])
            if not isinstance(phrases, list) or any(not isinstance(t, str) or not t.strip() for t in phrases):
                raise ValueError(f"条目 {key} 的 {field} 应为非空短语列表")
        if tier == "authored":
            layout = LOCAL_PATHS.get(e.get("type", "skill"))
            if repo != LOCAL or not layout or path != layout.format(key) or not (ROOT / path).is_file():
                raise ValueError(f"本地条目 {key} 缺失或路径不正确")
        elif repo not in sources:
            raise ValueError(f"未登记来源仓库 {repo}")
        if tier == "on_demand":
            bundle = sources[repo].get("bundle")
            if (bundle and not path.startswith(bundle + "/")) or (not bundle and not path.endswith("/SKILL.md")):
                raise ValueError(f"条目 {key} 的下载路径超出范围")
            if e.get("invocation") not in ("user", "model"):
                raise ValueError(f"条目 {key} 缺少有效的调用策略")
            include = e.get("include", [])
            if not isinstance(include, list) or not all(map(valid_path, include)):
                raise ValueError(f"条目 {key} 的附加路径无效")
            for root in paths_for(e, sources[repo]):
                if any(r == repo.casefold() and (p == root or p.startswith(root + "/")) for r, p in excluded):
                    raise ValueError(f"条目 {key} 包含已排除的路径")
    if {e["repo"] for e in entries} != set(sources) | {LOCAL}:
        raise ValueError("存在未使用的来源，或缺少本地技能")
    if len({(e["repo"], e["path"]) for e in entries}) != len(entries):
        raise ValueError("同一仓库中的路径重复登记")
    if {e["category"] for e in entries if e["tier"] != "excluded"} != set(db["domains"]):
        raise ValueError("有技术领域尚未收录可用条目")
    dirs = {p.name for p in (ROOT / "skills").iterdir() if p.is_dir()}
    if dirs != {e["id"] for e in entries if is_entrypoint(e)}:
        raise ValueError("本地技能目录与注册表不一致")
    for kind in ("playbook", "principles"):
        files = {p.relative_to(ROOT).as_posix() for p in ROOT.glob(LOCAL_PATHS[kind].format("*"))}
        if files != {e["path"] for e in entries if e.get("type") == kind and e["tier"] == "authored"}:
            raise ValueError(f"本地 {kind} 文件与注册表不一致")


def load():
    db = json.loads(CATALOG.read_text(encoding="utf-8"))
    validate(db)
    # 只读取本地文档的首行，标题随文档更新，无需在关键词中重复维护。
    for entry in db["entries"]:
        if entry["tier"] == "authored" and not is_entrypoint(entry):
            with (ROOT / entry["path"]).open(encoding="utf-8") as page:
                heading = page.readline().strip()
            if not heading.startswith("# "):
                raise ValueError(f"缺少文档标题：{entry['path']}")
            entry["titles"] = [normalize(heading[2:]), normalize(entry["summary"].partition(" / ")[0])]
    return db


def locate(e, db):
    if e["repo"] == LOCAL:
        return str(ROOT / e["path"])
    rev = db["sources"][e["repo"]]["revision"]
    return f"https://github.com/{e['repo']}/blob/{rev}/{e['path']}"


def normalize(text):
    # 中文与技术名词之间的空格可省略，保留英文单词之间的边界。
    text = re.sub(r"(?<=[一-鿿])(?=[a-z0-9])|(?<=[a-z0-9])(?=[一-鿿])", " ", text.casefold())
    return " ".join(text.split())


def route(entries, text, repo=None):
    """Match task terms first, then disambiguate by framework and target repository."""
    text = normalize(text)

    def matches(term):
        return re.search(r"(?<![a-z0-9])" + re.escape(term) + r"(?![a-z0-9])", text)

    def score(e):
        if is_entrypoint(e) or e["tier"] == "excluded" or e.get("invocation") == "user":
            return 0
        titles = e.get("titles", [])
        if text in titles:
            return float("inf")
        terms = {normalize(t) for t in [e["id"], *e.get("terms", [])]}
        terms.update(titles)
        hits = [t for t in terms if matches(t)]
        if not hits:
            return 0
        same_repo = repo and repo.casefold() == e["repo"].casefold()
        context = e.get("context", [])
        if context and not any(matches(normalize(t)) or
                               (same_repo and t.casefold() == repo.split("/")[-1].casefold())
                               for t in context):
            return 0
        # 本地流程的上下文只过滤歧义，不挤掉已有的框架专用条目。
        return sum(map(len, hits)) + (50 if same_repo else 0) + (10 if context and not titles else 0)

    ranked = [(score(e), e) for e in entries]
    return [e for value, e in sorted(ranked, key=lambda pair: -pair[0]) if value][:5]


def markdown(db):
    lines = ["# cstack 技能目录 / Skill catalog", "",
             "由 `scripts/query_catalog.py --markdown` 生成。外部条目为候选，按固定提交读取。使用前请核对依赖和运行环境。",
             "Generated from the registry. External entries are candidates pinned to Git revisions.",
             "Each link opens the source. Review dependencies and host requirements before use.", ""]
    for category, title in db["domains"].items():
        lines += [f"## {title} (`{category}`)", ""]
        for tier, label in TIERS.items():
            rows = [e for e in db["entries"] if e["category"] == category and e["tier"] == tier]
            if not rows:
                continue
            lines += [f"### {label} (`{tier}`)", ""]
            for e in rows:
                url = "../" + e["path"] if e["repo"] == LOCAL else locate(e, db)
                lines.append(f"- [`{e['id']}`]({url}) · {summary(e)} · {e['repo']}")
            lines.append("")
    return "\n".join(lines)


def summary(entry):
    if entry.get("type") == "playbook":
        return "本地流程 · " + entry["summary"]
    prefix = "仅限用户点名 / Explicit only · " if entry.get("invocation") == "user" else ""
    return prefix + entry["summary"]


def main():
    db = load()
    parser = ChineseParser(description=__doc__, epilog="示例　%(prog)s --route '推理服务的延迟忽高忽低'")
    parser.add_choice("--category", db["domains"], metavar="领域", help="按领域 ID 筛选，例如 kernel、training")
    parser.add_choice("--tier", TIERS, metavar="层级",
                      help="、".join(f"{label} {key}" for key, label in TIERS.items()))
    parser.add_argument("--search", metavar="关键词", help="搜索中英文摘要、技能 ID 或来源仓库")
    parser.add_argument("--repo", metavar="仓库", help="与 --route 配合，优先显示指定仓库的匹配项，例如 pytorch/pytorch")
    parser.add_argument("--explicit", action="store_true", help="仅当用户已点名时与 --install ID 一起使用")
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--route", metavar="任务", help="按任务推荐最多五个条目")
    action.add_argument("--install", metavar="ID", help="下载按需条目到本地缓存，输出入口文件路径")
    action.add_argument("--markdown", action="store_true", help="输出中英双语 Markdown 目录")
    action.add_argument("--check-consistency", action="store_true", help="检查注册表、本地入口和文档是否一致")
    args = parser.parse_args()
    if args.explicit and not args.install:
        parser.error("--explicit 只能与 --install ID 一起使用")
    entries = db["entries"]
    if args.markdown:
        sys.stdout.write(markdown(db))
        return
    if args.check_consistency:
        if (ROOT / "docs/SKILLS-CATALOG.md").read_text(encoding="utf-8") != markdown(db):
            raise ValueError("技能目录与注册表不一致，请用 --markdown 重新生成")
        print(f"目录检查通过，共 {len(entries)} 个条目，{len(db['sources'])} 个来源已锁定版本")
        return
    if args.install:
        e = next((e for e in entries if e["id"] == args.install), None)
        if not e or e["tier"] != "on_demand":
            parser.error(f"无法下载 {args.install}。请提供按需条目（on_demand）的完整 ID。")
        cache = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")).resolve() / "cstack"
        print(install(e, db["sources"][e["repo"]], cache, explicit=args.explicit))
        return
    if args.category:
        entries = [e for e in entries if e["category"] == args.category]
    if args.tier:
        entries = [e for e in entries if e["tier"] == args.tier]
    if args.search:
        keyword = normalize(args.search)
        entries = [e for e in entries if keyword in normalize(json.dumps(e, ensure_ascii=False))]
    if args.route is not None:
        entries = route(entries, args.route, args.repo)
    for e in entries:
        print(e["id"], e["category"], e["tier"], summary(e), locate(e, db), sep="\t")
    if not entries:
        sys.exit("本地目录中没有匹配项。请缩短任务描述，或用 --search 搜索关键词。")


if __name__ == "__main__":
    try:
        main()
    except (OSError, KeyError, ValueError, subprocess.SubprocessError) as exc:
        sys.exit(f"目录操作失败：{exc}")
