---
name: cstack-help
description: 查找 cstack 技能、来源和用法，解释哪种工程流程适合当前任务。只查询，不安装。
---

默认用中文回答，保留技能 ID、命令和技术名词。用户指定其他语言时按要求回答。

以下命令使用 `CSTACK={{CSTACK}}`。搜索外部资源或建议编写新技能前，先查本地目录。

- 按任务运行 `python3 "$CSTACK/scripts/query_catalog.py" --route "推理服务的延迟忽高忽低"`，把示例替换成用户的实际问题。按名称查找用 `--search "关键词"`。用 `--category` 或 `--tier` 缩小范围，用 `--help` 查看选项。
- 优先解释最适合当前问题的流程和所需证据。用 `--tier authored --search playbook` 列出本地流程，用 `--search infra-principles` 查工程原则。两者都可直接阅读，无需安装。外部条目给出 ID、适用仓库、限制和固定版本链接。
- 对按需条目可展示 `python3 "$CSTACK/scripts/query_catalog.py" --install ID`，说明它只会把文件缓存到客户端扫描目录之外。标有“仅限用户点名”的条目可用 `--search` 找到，仅在用户明确指定该技能时说明 `--explicit` 用法。参考条目需先审阅，排除项禁止安装。
- 如果没有匹配，说明本地目录缺少什么。仅凭名称搜索无结果，无法判断整个社区是否缺少这项能力。
