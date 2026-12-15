---
name: setup-cstack
description: 为指定项目和客户端安装、检查或卸载 cstack 的三个入口。支持 Codex、Antigravity、Claude Code 和 Cursor。
---

默认用中文说明操作和结果，保留命令、路径及原始报错。用户指定其他语言时按要求回答。

使用 `CSTACK={{CSTACK}}`，将 `PROJECT` 设为目标项目路径，`CLIENT` 设为用户选择的 `codex`、`antigravity`、`claude` 或 `cursor`。保护已有文件，不更改全局设置，也不安装上游技能。

先检查目录与入口状态。用户只要求检查时，到此为止。

```sh
python3 "$CSTACK/scripts/query_catalog.py" --check-consistency
python3 "$CSTACK/scripts/setup_cstack.py" --project "$PROJECT" --client "$CLIENT" --check
```

用户要求安装或更新时，若入口缺失或过旧，运行下面的命令后再用 `--check` 复查。遇到文件冲突时保留原文件并说明原因。

```sh
python3 "$CSTACK/scripts/setup_cstack.py" --project "$PROJECT" --client "$CLIENT"
```

仅在用户明确要求卸载时加 `--remove`。Codex 和 Antigravity 共用入口，卸载前说明两者都会受影响。条件允许时在新会话中验证客户端能找到入口，分别报告文件检查和客户端识别结果。
