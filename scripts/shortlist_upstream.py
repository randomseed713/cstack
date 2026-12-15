"""离线筛选一份 upstream.txt，输出最多 30 条待核实的工程线索。"""
from collections import Counter
import json
from pathlib import Path
import re
import sys

from github_events import event_priority
from query_catalog import ChineseParser, normalize


def priority(kind, title):
    if kind == "新技能候选":
        return 5, "技能与依赖"
    if kind in ("已跟踪", "技能变化"):
        score = 4 if kind == "已跟踪" else 3
        return (score if Path(title).name == "SKILL.md" else 2), "技能与依赖"
    if kind == "工程资料" and re.search(r"(^|/)rfcs?(?:\b|_)", title, re.I):
        return 3, "架构演进"
    return event_priority(kind, title)


def shortlist(report):
    ranked = []
    total = 0
    footer = ""
    for line in report:
        row = line.rstrip("\n")
        if "\t" not in row:
            footer = row
            continue
        kind, marker, *names, url = row.split("\t")
        match = re.fullmatch(r"https://github\.com/([\w.-]+/[\w.-]+)/(blob|pull|issues|releases)/\S+", url)
        if not match or len(names) != (2 if marker == "R100" else 1):
            raise ValueError("候选记录格式有误")
        # 动态标题按 JSON 转义，评分和去重用原文，输出仍保留单行转义。
        git = match[2] == "blob"
        title = names[-1] if git else json.loads(names[0])
        if not isinstance(title, str):
            raise ValueError("候选标题应为字符串")
        total += 1
        result = priority(kind, title)
        if result:
            score, topic = result
            repo = match[1].casefold()
            key = url if git else normalize(title)
            ranked.append((score, "" if git else marker, url, repo, key, topic, row))
    if not re.fullmatch(rf"共 {total} 条待审阅记录，\d+ 项检查失败。", footer):
        raise ValueError("报告不完整或条数不符，请检查 upstream.txt")

    repos, topics = Counter(), Counter()
    links, seen, covered = set(), set(), set()
    rows = []
    for score, _, url, repo, key, topic, row in sorted(ranked, reverse=True):
        if url in links or (repo, key) in seen or repos[repo] >= 3 or topics[topic] >= 6:
            continue
        if score < 5 and (repo, topic) in covered:
            continue
        links.add(url)
        seen.add((repo, key))
        covered.add((repo, topic))
        repos[repo] += 1
        topics[topic] += 1
        rows.append(f"{score}\t{topic}\t{row}")
        if len(rows) == 30:
            break
    return "\n".join([f"{footer} 精选 {len(rows)} 条，涉及 {len(repos)} 个仓库。",
                      "分数仅供安排审阅顺序。标题和路径来自上游，请核实原文、测试和适用条件。", *rows])


if __name__ == "__main__":
    parser = ChineseParser(description=__doc__)
    parser.add_argument("report", type=Path, metavar="报告", help="一次扫描输出的完整 upstream.txt")
    args = parser.parse_args()
    try:
        with args.report.open(encoding="utf-8") as report:
            print(shortlist(report))
    except (OSError, ValueError) as exc:
        sys.exit(f"筛选失败：{exc}")
