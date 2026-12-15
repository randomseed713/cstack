"""从公开 GitHub 元数据中筛选工程线索，不读取或执行候选中的指令。"""
import json
import os
import re
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen


SIGNALS = re.compile(
    r"\b(?:perf|performance|benchmarks?|throughput|latency|speedup|regressions?|hangs?|deadlock|oom|"
    r"memory leak|crash(?:es)?|correctness|precision|numerics|data loss|corruption|"
    r"checkpoints?|checkpointing|collectives?|sharding|quantization|kernels?|kv[- ]cache|"
    r"distributed|fault tolerance|breaking change|deprecat\w*)\b|"
    r"性能|吞吐|延迟|回归|卡死|精度|显存|断点续训|分布式|算子", re.I)


def event_priority(kind, title):
    """按标题和状态安排审阅顺序，不推断改动效果。"""
    merged = kind in ("PR merged", "RFC/PR merged")
    if (merged or kind.startswith("Issue ")) and re.search(
            r"\b(?:post[- ]?mortem|root[- ]cause analysis|incident review)\b|故障复盘|事故复盘|根因分析", title, re.I):
        return 5, "故障与恢复"
    if re.search(r"\b(?:chore|docs?|ci|typos?|backport|revert)\b", title, re.I):
        return None
    if kind in ("RFC/PR open", "RFC/Issue open"):
        return 2, "架构演进"
    if not merged:
        return None
    if re.search(r"\b(?:deadlocks?|hangs?|oom|crash(?:es)?|memory leak|data loss|fault tolerance)\b|"
                 r"\bcheckpoint\w*\b.*\b(?:errors?|failures?|blocked|restore|resume)\b|"
                 r"死锁|卡死|崩溃|内存泄漏|数据丢失|容错|断点续训", title, re.I):
        return 4, "故障与恢复"
    if re.search(r"\b(?:perf|performance|speedup|faster|latency|throughput)\b|性能|加速|吞吐|延迟", title, re.I):
        metric = re.search(r"(?<![a-zA-Z0-9_])\d+(?:\.\d+)?(?:%|[xX]\b|倍|×)", title)
        return (5 if metric else 3), "性能优化"
    if re.search(r"\b(?:fix(?:es)?|bugfix|prevent|guard)\b|修复|纠正|避免", title, re.I):
        if re.search(r"\b(?:precision|accuracy|rounding|regressions?|race|numerics|mismatch|overflow|"
                     r"correctness|corruption|incorrect|wrong|nan)\b|精度|回归|错误|溢出|竞态", title, re.I):
            return 4, "正确性修复"
    if kind == "RFC/PR merged" or re.search(
            r"\b(?:redesign|architecture|decouple|breaking change)\b|架构|解耦", title, re.I):
        return 4, "架构演进"


def page(repo, resource, **params):
    query = urlencode(dict(per_page=100, **params))
    request = Request(f"https://api.github.com/repos/{repo}/{resource}?{query}",
                      headers={"Accept": "application/vnd.github+json", "User-Agent": "cstack-upstream"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        request.add_unredirected_header("Authorization", f"Bearer {token}")
    with urlopen(request, timeout=30) as response:
        return json.load(response), 'rel="next"' in response.headers.get("Link", "")


def events(repo, since, until):
    """按更新时间扫描 Issue 和 PR，另检查最近 100 个 Release 的发布时间。"""
    if since > until:
        raise ValueError("上次扫描时间晚于当前时间")
    rows = {}
    url = f"https://github.com/{repo}"
    number = 1
    while True:
        items, more = page(repo, "issues", since=since, state="all", sort="updated",
                           direction="desc", page=number)
        for item in items:
            if not since < item["updated_at"] <= until:
                continue
            title = item["title"]
            tags = " ".join(label["name"] for label in item["labels"])
            signal = f"{title} {tags}"
            rfc = re.search(r"\bRFC\b|设计提案", signal, re.I)
            key = item["number"]
            state = item["state"]
            kind, path = "Issue", "issues"
            if "pull_request" in item:
                kind, path = "PR", "pull"
                if item["pull_request"].get("merged_at"):
                    state = "merged"
            if rfc:
                kind = f"RFC/{kind}"
            label = f"{kind} {state}"
            if not rfc and not SIGNALS.search(signal) and not event_priority(label, title):
                continue
            rows[key] = f"{label}\t{item['updated_at']}\t{json.dumps(title, ensure_ascii=False)}\t{url}/{path}/{key}"
        if not more:
            break
        number += 1
    releases, _ = page(repo, "releases")
    for release in releases:
        if release["draft"] or not since < (release["published_at"] or "") <= until:
            continue
        tag = release["tag_name"]
        kind = "Release 预发布" if release["prerelease"] else "Release 正式版"
        rows[tag] = f"{kind}\t{release['published_at']}\t{json.dumps(tag, ensure_ascii=False)}\t{url}/releases/tag/{quote(tag, safe='')}"
    return list(rows.values())
