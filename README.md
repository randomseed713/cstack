# cstack

面向通用软件工程和 AI Infra 的 Agent Skill 工具集。v0.2 提供 12 个跨框架工程流程和 [8 条工程原则](principles/infra-principles.md)。项目仍只安装三个入口，按任务读取所需内容。

三个入口默认用中文交流，保留英文技术名词、命令、API 和原始报错。可以直接指定其他回复语言。项目内代码与文档沿用目标仓库的语言习惯。上游 Skill 保留原文，目录提供中文说明。

[中英目录](docs/SKILLS-CATALOG.md) · [机读档案](catalog/skills-registry.yaml) · [路由用例](evals/routing.json)

## 快速使用

在本仓库运行以下命令。需要 Python 3.9+ 和支持部分克隆的 Git。查询及项目安装无需访问网络。

```sh
python3 scripts/validate_cstack.py
python3 scripts/query_catalog.py --route '帮我看看显存够不够'
python3 scripts/query_catalog.py --route '推理服务的延迟忽高忽低'
python3 scripts/query_catalog.py --route '训练卡死，日志显示 NCCL timeout'
python3 scripts/query_catalog.py --category kernel --search triton
python3 scripts/query_catalog.py --tier reference_or_sanitize
```

将入口安装到已有项目，替换下面的项目路径。

```sh
PROJECT=/path/to/your/project
python3 scripts/setup_cstack.py --project "$PROJECT" --client codex
python3 scripts/setup_cstack.py --project "$PROJECT" --client codex --check
```

| 客户端 | `--client` | 项目目录 | 新会话调用示例 |
|---|---|---|---|
| Codex | `codex` | `.agents/skills` | `$cstack-mode 排查推理性能回归` |
| Antigravity | `antigravity` | `.agents/skills` | `/cstack-help 查找算子精度验证方法` |
| Claude Code | `claude` | `.claude/skills` | `/setup-cstack` |
| Cursor | `cursor` | `.cursor/skills` | `/cstack-mode` |

Codex 与 Antigravity 共用一份安装。入口文件会写入本机 cstack 路径，保留本仓库并避免提交这些本机文件。移动仓库或更新入口后重跑安装命令。安装器会先检查所有目标，遇到已有的非托管文件、修改过的内容或软链接时停止。卸载用 `--remove`，共享目录的客户端会一起失去这些入口。

## 查询和按需读取

- `cstack-mode` 根据任务和项目证据选择最少的流程，再按目标环境验证。
- `cstack-help` 只查目录。无命中时可以改用短语、技术名或类别。
- `setup-cstack` 管理上述三个本地入口。

### 本地工程流程

例如，用户问“断点续训后为什么重复读了数据”，先查看[检查点保存与恢复](playbooks/checkpoint-recovery.md)，核对已提交的训练进度和数据游标。仅在需要了解某个框架的具体行为时，再查对应的实现和测试。

```sh
python3 scripts/query_catalog.py --tier authored --search playbook
python3 scripts/query_catalog.py --route '断点续训后为什么重复读了数据'
python3 scripts/query_catalog.py --tier authored --route '推理服务的延迟忽高忽低'
```

| 当前目标 | 推荐流程 |
|---|---|
| 理解与设计 | [基础设施调查](playbooks/infrastructure-investigation.md) · [架构设计](playbooks/architecture-design.md) |
| 开发与迁移 | [模型接入](playbooks/model-integration.md) · [算子开发](playbooks/kernel-engineering.md) · [基础设施迁移](playbooks/infrastructure-migration.md) |
| 精度与性能 | [数值正确性](playbooks/numerical-correctness.md) · [性能分析](playbooks/performance-analysis.md) · [性能优化](playbooks/performance-optimization.md) |
| 故障与恢复 | [分布式排障](playbooks/distributed-debugging-workflow.md) · [检查点恢复](playbooks/checkpoint-recovery.md) · [生产故障](playbooks/production-incident.md) |
| 资源与成本 | [容量规划](playbooks/capacity-planning.md) |

本地自研条目（`authored`）中，只有 `skills/` 下的三个入口会部署到客户端。`playbooks/` 和 `principles/` 下的 Markdown 文件留在本仓库，按查询结果直接读取，无需下载。更新已有项目的入口时，重新运行上面的安装命令。

### 选择配套技能

路由按中英文短语、技术上下文和 ID 匹配，最多返回五条。直接输入本地文档标题或目录中文名时，对应条目排在首位。例如，`--route '性能分析'` 优先返回本地流程。描述问题时保留“检查点”“训练进度”等线索，有助于区分训练恢复与普通文件恢复。

已知仓库时加 `--repo owner/repo`。同一句“优化 Triton kernel”会根据目标仓库优先推荐 vLLM 或 TensorRT-LLM 的技能。Triton Server 部署任务则按 PyTorch、TorchScript 或 ONNX 区分，未说明格式时先查通用配置文档。结果包含候选 ID、领域、层级、摘要及固定版本链接。执行前还要核对版本、宿主仓库和工具依赖。

```sh
python3 scripts/query_catalog.py --route '吞吐下降，需要分析 torch profiler'
python3 scripts/query_catalog.py --route '优化 Triton kernel' --repo NVIDIA/TensorRT-LLM
python3 scripts/query_catalog.py --install pstack-playbook-perf-issue
python3 scripts/query_catalog.py --install llm-torch-profiler-analysis
```

`--install` 只接受档案中的精确 `on_demand` ID，按 Git 提交拉取到 `${XDG_CACHE_HOME:-$HOME/.cache}/cstack` 下，打印供 Agent 读取的入口路径。外部文件留在客户端发现目录之外，无需重启客户端。脚本不会执行上游代码，也不会安装系统依赖。

调用策略与安装层级相互独立。`invocation: user` 的技能只在查询中展示，不参与自动路由。用户点名技能后才能使用 `--explicit`，例如 `--install pstack-tdd --explicit`。该参数无法解锁参考项或排除项。`invocation: model` 允许自动匹配。读取流程或下载整个目录不代表可以调用里面的所有技能。

缓存按仓库、提交和所选路径隔离。每次使用前按首次下载时记录的 Git 对象 ID 校验入口、脚本和引用文件。缓存完整时可离线复用。发现缺失、内容变化或多余文件时，先重新下载并验证，成功后再替换缓存。离线时校验失败会报错。请勿在缓存里保留本地修改。此检查依赖可信的本机校验清单，无法识别缓存与清单同时被篡改的情形。

通常只获取对应 Skill 目录。跨目录依赖用 `include` 逐项声明同一仓库中的相对路径，保留上游目录结构。例如 `llm-torch-profiler-analysis` 会一并获取来源说明、流水线分析和模型层追踪两个配套技能。pstack 取完整 `pstack/`，保留流程、原则、脚本和适配文档。mattpocock 取 `skills/`，保留 `grill-with-docs` 所依赖的 `grilling`、`domain-modeling` 等。安装范围与进入模型的文本量分开控制。

外部来源均是待实测的候选。上游对客户端、模型、代理、提交或发布的指令不能扩大用户授权。仅在符合当前项目约束时采用相应步骤。参考项只能查阅，排除项不参与路由和安装。

## 维护与验证

只为解决用户的实际问题执行必要验证。复用已有日志、测试和结果，日常维护只运行确定性的目录与路由检查。不要为了评估 cstack 单独安排 Agent 完成任务、对照实验或历史回放。用户明确要求的性能测试、精度验证等工程工作照常进行。

注册表采用 YAML 1.2 的 JSON 子集，Python 标准库即可读取。它同时维护 26 个 AI Infra 技术领域、通用工程、技能治理、来源提交及精确路径。新增条目时验证实际入口、跨目录引用和适用场景，补充命中及误触发用例，然后重新生成目录并检查。

```sh
python3 scripts/query_catalog.py --markdown > docs/SKILLS-CATALOG.md
python3 scripts/query_catalog.py --check-consistency
python3 scripts/validate_cstack.py
```

验证包含目录同步、本地文档链接、入口、路由、排除、安装冲突与卸载。发现列表设 2,500 字节静态上限。此检查只覆盖入口元数据，实际常驻增量以客户端请求为准，目标不超过 2,500 Tokens。

## 上游更新

```sh
python3 scripts/sync_upstream.py --repo cursor/plugins
python3 scripts/sync_upstream.py
```

网络检查对比默认分支与锁定提交，检查整棵 Skill 目录、`include` 依赖或指定参考文件的增删改。报告保留英文状态码并附中文说明。请重点查看需要审阅的变化（`review`）和未能检查的来源（`unavailable`）。失败项返回非零退出码。检查不改写锁定提交。

GitHub Actions 在推送和 PR 上离线验证。在默认分支启用工作流后，每周一 09:17（北京时间）或手动触发时生成 `upstream-report`。审核变更时检查真实调用方、测试与已有运行证据。用中文记录提炼的工程经验，注明适用条件并附上游原始链接。更新来源提交后重新生成目录。回滚时恢复上一个审阅通过的注册表和目录。该阶段不自动合入、不上传用户会话，也不将源码更新视为工程能力提升。
