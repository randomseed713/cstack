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
            if not rfc and not SIGNALS.search(signal):
                continue
            key = item["number"]
            state = item["state"]
            kind, path = "Issue", "issues"
            if "pull_request" in item:
                kind, path = "PR", "pull"
                if item["pull_request"].get("merged_at"):
                    state = "merged"
            if rfc:
                kind = f"RFC/{kind}"
            rows[key] = f"{kind} {state}\t{item['updated_at']}\t{json.dumps(title, ensure_ascii=False)}\t{url}/{path}/{key}"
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
