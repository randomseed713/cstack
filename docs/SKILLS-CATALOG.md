# cstack 技能目录 / Skill catalog

由 `scripts/query_catalog.py --markdown` 生成。外部条目为候选，按固定提交读取。使用前请核对依赖和运行环境。
Generated from the registry. External entries are candidates pinned to Git revisions.
Each link opens the source. Review dependencies and host requirements before use.

## 通用工程 / Software engineering (`general-swe`)

### 本地自研 (`authored`)

- [`architecture-design`](../playbooks/architecture-design.md) · 本地流程 · AI Infra 架构设计与选型 / Architecture design · randomseed713/cstack
- [`infra-principles`](../principles/infra-principles.md) · AI Infra 八条工程原则 / AI infrastructure principles · randomseed713/cstack

### 按需加载 (`on_demand`)

- [`grilling`](https://github.com/mattpocock/skills/blob/665a2d04a818b88e57e5f535f958794134857c25/skills/productivity/grilling/SKILL.md) · 追问设计决策 / Interview · mattpocock/skills
- [`grill-me`](https://github.com/mattpocock/skills/blob/665a2d04a818b88e57e5f535f958794134857c25/skills/productivity/grill-me/SKILL.md) · 仅限用户点名 / Explicit only · 显式追问 / Interview shortcut · mattpocock/skills
- [`grill-with-docs`](https://github.com/mattpocock/skills/blob/665a2d04a818b88e57e5f535f958794134857c25/skills/engineering/grill-with-docs/SKILL.md) · 仅限用户点名 / Explicit only · 需求澄清和决策记录 / Interview and ADR · mattpocock/skills
- [`domain-modeling`](https://github.com/mattpocock/skills/blob/665a2d04a818b88e57e5f535f958794134857c25/skills/engineering/domain-modeling/SKILL.md) · 领域建模 / Domain modeling · mattpocock/skills
- [`handoff`](https://github.com/mattpocock/skills/blob/665a2d04a818b88e57e5f535f958794134857c25/skills/productivity/handoff/SKILL.md) · 仅限用户点名 / Explicit only · 跨会话交接 / Session handoff · mattpocock/skills
- [`diagnosing-bugs`](https://github.com/mattpocock/skills/blob/665a2d04a818b88e57e5f535f958794134857c25/skills/engineering/diagnosing-bugs/SKILL.md) · 故障定位 / Debugging · mattpocock/skills
- [`code-review`](https://github.com/mattpocock/skills/blob/665a2d04a818b88e57e5f535f958794134857c25/skills/engineering/code-review/SKILL.md) · 代码评审 / Code review · mattpocock/skills
- [`wayfinder`](https://github.com/mattpocock/skills/blob/665a2d04a818b88e57e5f535f958794134857c25/skills/engineering/wayfinder/SKILL.md) · 仅限用户点名 / Explicit only · 多会话规划 / Multi-session planning · mattpocock/skills
- [`prototype`](https://github.com/mattpocock/skills/blob/665a2d04a818b88e57e5f535f958794134857c25/skills/engineering/prototype/SKILL.md) · 原型验证 / Prototype · mattpocock/skills
- [`research`](https://github.com/mattpocock/skills/blob/665a2d04a818b88e57e5f535f958794134857c25/skills/engineering/research/SKILL.md) · 技术调研 / Research · mattpocock/skills
- [`pstack-architect`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/architect/SKILL.md) · 仅限用户点名 / Explicit only · 设计接口、类型与模块边界 / Skill · architect · cursor/plugins
- [`pstack-arena`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/arena/SKILL.md) · 仅限用户点名 / Explicit only · 独立实现并比较多种方案 / Skill · arena · cursor/plugins
- [`pstack-automate-me`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/automate-me/SKILL.md) · 仅限用户点名 / Explicit only · 从工作习惯提炼个人流程 / Skill · automate me · cursor/plugins
- [`pstack-benchmark-checklist`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/benchmark-checklist/SKILL.md) · 仅限用户点名 / Explicit only · 检查基准数据是否可信 / Skill · benchmark checklist · cursor/plugins
- [`pstack-blast-radius`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/blast-radius/SKILL.md) · 仅限用户点名 / Explicit only · 分析改动的影响范围 / Skill · blast radius · cursor/plugins
- [`pstack-bro`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/bro/SKILL.md) · 仅限用户点名 / Explicit only · 用通俗语言重述上条消息 / Skill · bro · cursor/plugins
- [`pstack-correct`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/correct/SKILL.md) · 仅限用户点名 / Explicit only · 用工程约束防止重复犯错 / Skill · correct · cursor/plugins
- [`pstack-create-formal-verification-skill`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/create-formal-verification-skill/SKILL.md) · 仅限用户点名 / Explicit only · 创建形式化验证技能 / Skill · create formal verification skill · cursor/plugins
- [`pstack-create-verification-skill`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/create-verification-skill/SKILL.md) · 仅限用户点名 / Explicit only · 创建项目行为验证技能 / Skill · create verification skill · cursor/plugins
- [`pstack-figure-it-out`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/figure-it-out/SKILL.md) · 仅限用户点名 / Explicit only · 为复杂任务设计验证流程 / Skill · figure it out · cursor/plugins
- [`pstack-how`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/how/SKILL.md) · 仅限用户点名 / Explicit only · 讲解系统如何运行 / Skill · how · cursor/plugins
- [`pstack-in-your-own-words`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/in-your-own-words/SKILL.md) · 仅限用户点名 / Explicit only · 复述目标并核对理解 / Skill · in your own words · cursor/plugins
- [`pstack-interrogate`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/interrogate/SKILL.md) · 仅限用户点名 / Explicit only · 多角度审查代码并验证发现 / Skill · interrogate · cursor/plugins
- [`pstack-ketchup-video`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/ketchup-video/SKILL.md) · 仅限用户点名 / Explicit only · 用短视频回顾进展 / Skill · ketchup video · cursor/plugins
- [`pstack-ketchup`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/ketchup/SKILL.md) · 仅限用户点名 / Explicit only · 回顾进展和待决事项 / Skill · ketchup · cursor/plugins
- [`pstack-maintain-formal-verification-skill`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/maintain-formal-verification-skill/SKILL.md) · 仅限用户点名 / Explicit only · 维护形式化验证技能 / Skill · maintain formal verification skill · cursor/plugins
- [`pstack-maintain-verification-skill`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/maintain-verification-skill/SKILL.md) · 仅限用户点名 / Explicit only · 同步验证流程与实际行为 / Skill · maintain verification skill · cursor/plugins
- [`pstack-make-bot-ui`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/make-bot-ui/SKILL.md) · 仅限用户点名 / Explicit only · 构建机器人控制面板 / Skill · make bot ui · cursor/plugins
- [`pstack-no-comments`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/no-comments/SKILL.md) · 仅限用户点名 / Explicit only · 审查并精简代码注释 / Skill · no comments · cursor/plugins
- [`pstack-no-prose`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/no-prose/SKILL.md) · 仅限用户点名 / Explicit only · 用自动检查替代冗长规则 / Skill · no prose · cursor/plugins
- [`pstack-poteto-help`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/poteto-help/SKILL.md) · 仅限用户点名 / Explicit only · 查询 pstack 用法 / Skill · poteto help · cursor/plugins
- [`pstack-poteto-mode`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/poteto-mode/SKILL.md) · 仅限用户点名 / Explicit only · 编排 pstack 工作流 / Skill · poteto mode · cursor/plugins
- [`pstack-principle-attack-the-premise`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/principle-attack-the-premise/SKILL.md) · 仅限用户点名 / Explicit only · 检验反复失败的共同前提 / Principle · attack the premise · cursor/plugins
- [`pstack-principle-boundary-discipline`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/principle-boundary-discipline/SKILL.md) · 仅限用户点名 / Explicit only · 在系统边界验证输入 / Principle · boundary discipline · cursor/plugins
- [`pstack-principle-build-the-lever`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/principle-build-the-lever/SKILL.md) · 仅限用户点名 / Explicit only · 用可重复运行的工具完成验证 / Principle · build the lever · cursor/plugins
- [`pstack-principle-encode-lessons-in-structure`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/principle-encode-lessons-in-structure/SKILL.md) · 仅限用户点名 / Explicit only · 将经验落实为自动检查 / Principle · encode lessons in structure · cursor/plugins
- [`pstack-principle-exhaust-the-design-space`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/principle-exhaust-the-design-space/SKILL.md) · 仅限用户点名 / Explicit only · 用原型比较备选设计 / Principle · exhaust the design space · cursor/plugins
- [`pstack-principle-experience-first`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/principle-experience-first/SKILL.md) · 仅限用户点名 / Explicit only · 优先考虑用户体验 / Principle · experience first · cursor/plugins
- [`pstack-principle-explain-the-number`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/principle-explain-the-number/SKILL.md) · 仅限用户点名 / Explicit only · 解释测量结果与限制因素 / Principle · explain the number · cursor/plugins
- [`pstack-principle-fix-root-causes`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/principle-fix-root-causes/SKILL.md) · 仅限用户点名 / Explicit only · 修复根因 / Principle · fix root causes · cursor/plugins
- [`pstack-principle-foundational-thinking`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/principle-foundational-thinking/SKILL.md) · 仅限用户点名 / Explicit only · 先明确数据结构和共享状态 / Principle · foundational thinking · cursor/plugins
- [`pstack-principle-guard-the-context-window`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/principle-guard-the-context-window/SKILL.md) · 仅限用户点名 / Explicit only · 控制上下文开销 / Principle · guard the context window · cursor/plugins
- [`pstack-principle-laziness-protocol`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/principle-laziness-protocol/SKILL.md) · 仅限用户点名 / Explicit only · 以最小改动解决问题 / Principle · laziness protocol · cursor/plugins
- [`pstack-principle-make-operations-idempotent`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/principle-make-operations-idempotent/SKILL.md) · 仅限用户点名 / Explicit only · 保证操作幂等 / Principle · make operations idempotent · cursor/plugins
- [`pstack-principle-migrate-callers-then-delete-legacy-apis`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) · 仅限用户点名 / Explicit only · 迁移调用方后删除旧接口 / Principle · migrate callers then delete legacy apis · cursor/plugins
- [`pstack-principle-minimize-reader-load`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/principle-minimize-reader-load/SKILL.md) · 仅限用户点名 / Explicit only · 降低代码阅读成本 / Principle · minimize reader load · cursor/plugins
- [`pstack-principle-model-the-domain`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/principle-model-the-domain/SKILL.md) · 仅限用户点名 / Explicit only · 用数据结构表达领域规则 / Principle · model the domain · cursor/plugins
- [`pstack-principle-never-block-on-the-human`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/principle-never-block-on-the-human/SKILL.md) · 仅限用户点名 / Explicit only · 在授权内推进可逆工作 / Principle · never block on the human · cursor/plugins
- [`pstack-principle-outcome-oriented-execution`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/principle-outcome-oriented-execution/SKILL.md) · 仅限用户点名 / Explicit only · 按最终目标组织迁移 / Principle · outcome oriented execution · cursor/plugins
- [`pstack-principle-prove-it-works`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/principle-prove-it-works/SKILL.md) · 仅限用户点名 / Explicit only · 验证真实交付结果 / Principle · prove it works · cursor/plugins
- [`pstack-principle-redesign-from-first-principles`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/principle-redesign-from-first-principles/SKILL.md) · 仅限用户点名 / Explicit only · 从基本需求重新审视设计 / Principle · redesign from first principles · cursor/plugins
- [`pstack-principle-separate-before-serializing-shared-state`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/principle-separate-before-serializing-shared-state/SKILL.md) · 仅限用户点名 / Explicit only · 优先隔离并发写入 / Principle · separate before serializing shared state · cursor/plugins
- [`pstack-principle-sequence-verifiable-units`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/principle-sequence-verifiable-units/SKILL.md) · 仅限用户点名 / Explicit only · 将工作拆成可验证的步骤 / Principle · sequence verifiable units · cursor/plugins
- [`pstack-principle-subtract-before-you-add`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/principle-subtract-before-you-add/SKILL.md) · 仅限用户点名 / Explicit only · 新增前先删减 / Principle · subtract before you add · cursor/plugins
- [`pstack-principle-test-behavior-not-implementation`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/principle-test-behavior-not-implementation/SKILL.md) · 仅限用户点名 / Explicit only · 按可观察行为编写测试 / Principle · test behavior not implementation · cursor/plugins
- [`pstack-principle-type-system-discipline`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/principle-type-system-discipline/SKILL.md) · 仅限用户点名 / Explicit only · 用类型约束非法状态 / Principle · type system discipline · cursor/plugins
- [`pstack-recall`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/recall/SKILL.md) · 仅限用户点名 / Explicit only · 从历史会话恢复上下文 / Skill · recall · cursor/plugins
- [`pstack-reflect`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/reflect/SKILL.md) · 仅限用户点名 / Explicit only · 复盘会话并提出技能改进建议 / Skill · reflect · cursor/plugins
- [`pstack-reframe`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/reframe/SKILL.md) · 仅限用户点名 / Explicit only · 重新界定问题 / Skill · reframe · cursor/plugins
- [`pstack-setup-pstack`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/setup-pstack/SKILL.md) · 配置 pstack 的角色与模型 / Skill · setup pstack · cursor/plugins
- [`pstack-sharpen`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/sharpen/SKILL.md) · 仅限用户点名 / Explicit only · 改进提示词 / Skill · sharpen · cursor/plugins
- [`pstack-show-me-your-work`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/show-me-your-work/SKILL.md) · 仅限用户点名 / Explicit only · 记录关键决策和依据 / Skill · show me your work · cursor/plugins
- [`pstack-statechart`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/statechart/SKILL.md) · 仅限用户点名 / Explicit only · 验证并绘制状态机 / Skill · statechart · cursor/plugins
- [`pstack-swarm`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/swarm/SKILL.md) · 仅限用户点名 / Explicit only · 拆分并汇总多代理任务 / Skill · swarm · cursor/plugins
- [`pstack-tdd`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/tdd/SKILL.md) · 仅限用户点名 / Explicit only · 测试驱动开发 / Skill · tdd · cursor/plugins
- [`pstack-teach`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/teach/SKILL.md) · 仅限用户点名 / Explicit only · 讲解改动的原理与动机 / Skill · teach · cursor/plugins
- [`pstack-technical-writing`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/technical-writing/SKILL.md) · 仅限用户点名 / Explicit only · 撰写技术文档 / Skill · technical writing · cursor/plugins
- [`pstack-typescript-best-practices`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/typescript-best-practices/SKILL.md) · 仅限用户点名 / Explicit only · TypeScript 开发实践 / Skill · typescript best practices · cursor/plugins
- [`pstack-unslop`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/unslop/SKILL.md) · 仅限用户点名 / Explicit only · 精简生硬的文字 / Skill · unslop · cursor/plugins
- [`pstack-why`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/why/SKILL.md) · 仅限用户点名 / Explicit only · 追溯历史设计决策 / Skill · why · cursor/plugins
- [`pstack-playbook-authoring-a-skill`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/poteto-mode/playbooks/authoring-a-skill.md) · 编写或修改技能 / Playbook · authoring a skill · cursor/plugins
- [`pstack-playbook-autonomous-run`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/poteto-mode/playbooks/autonomous-run.md) · 持续执行长任务 / Playbook · autonomous run · cursor/plugins
- [`pstack-playbook-autopilot-full`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/poteto-mode/playbooks/autopilot-full.md) · 并行验证并合并独立 PR / Playbook · autopilot full · cursor/plugins
- [`pstack-playbook-autopilot-stack`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/poteto-mode/playbooks/autopilot-stack.md) · 准备并验证待审 PR / Playbook · autopilot stack · cursor/plugins
- [`pstack-playbook-babysit`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/poteto-mode/playbooks/babysit.md) · 跟进 PR 冲突、评审与 CI / Playbook · babysit · cursor/plugins
- [`pstack-playbook-bug-fix`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/poteto-mode/playbooks/bug-fix.md) · 复现并修复缺陷 / Playbook · bug fix · cursor/plugins
- [`pstack-playbook-eval`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/poteto-mode/playbooks/eval.md) · 盲评技能或提示词变更 / Playbook · eval · cursor/plugins
- [`pstack-playbook-feature`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/poteto-mode/playbooks/feature.md) · 实现新功能 / Playbook · feature · cursor/plugins
- [`pstack-playbook-hillclimb`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/poteto-mode/playbooks/hillclimb.md) · 通过对照实验持续优化指标 / Playbook · hillclimb · cursor/plugins
- [`pstack-playbook-investigation`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/poteto-mode/playbooks/investigation.md) · 只读调查代码 / Playbook · investigation · cursor/plugins
- [`pstack-playbook-multi-phase-plan`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/poteto-mode/playbooks/multi-phase-plan.md) · 制定分阶段计划 / Playbook · multi phase plan · cursor/plugins
- [`pstack-playbook-opening-a-pr`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/poteto-mode/playbooks/opening-a-pr.md) · 创建拉取请求 / Playbook · opening a pr · cursor/plugins
- [`pstack-playbook-pause-safely`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/poteto-mode/playbooks/pause-safely.md) · 安全暂停任务并保存进度 / Playbook · pause safely · cursor/plugins
- [`pstack-playbook-perf-issue`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/poteto-mode/playbooks/perf-issue.md) · 定位并修复性能回归 / Playbook · perf issue · cursor/plugins
- [`pstack-playbook-prototype`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/poteto-mode/playbooks/prototype.md) · 用原型验证设计 / Playbook · prototype · cursor/plugins
- [`pstack-playbook-refactoring`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/poteto-mode/playbooks/refactoring.md) · 保持行为不变的重构 / Playbook · refactoring · cursor/plugins
- [`pstack-playbook-runtime-forensics`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/poteto-mode/playbooks/runtime-forensics.md) · 诊断运行时异常 / Playbook · runtime forensics · cursor/plugins
- [`pstack-playbook-session-pickup`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/poteto-mode/playbooks/session-pickup.md) · 接续之前的会话 / Playbook · session pickup · cursor/plugins
- [`pstack-playbook-shipping`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/poteto-mode/playbooks/shipping.md) · 按依赖顺序验证并合并 PR / Playbook · shipping · cursor/plugins
- [`pstack-playbook-trace-forensics`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/poteto-mode/playbooks/trace-forensics.md) · 分析性能采样与追踪文件 / Playbook · trace forensics · cursor/plugins
- [`pstack-playbook-visual-parity`](https://github.com/cursor/plugins/blob/c0458dfddcfdf623f4dbba4d9a9421946462367f/pstack/skills/poteto-mode/playbooks/visual-parity.md) · 比对界面视觉效果 / Playbook · visual parity · cursor/plugins

### 仅供参考 (`reference_or_sanitize`)

- [`pstack-mirror`](https://github.com/backnotprop/pstack/blob/58ed5ba6de650f1388de151375a9ba0b98ffba94/MIRROR.md) · 客户端适配参考 / Mirror workflow · backnotprop/pstack

### 禁止安装 (`excluded`)

- [`excluded-cstack`](https://github.com/irg1008/cstack/blob/b7e1933fa7485bb9bf937922862a7fc1fa43b738/README.md) · 同名仓库 / Namespace collision · irg1008/cstack

## 技能治理 / Skill operations (`meta-skill-ops`)

### 本地自研 (`authored`)

- [`cstack-mode`](../skills/cstack-mode/SKILL.md) · 任务编排 / Route a task · randomseed713/cstack
- [`cstack-help`](../skills/cstack-help/SKILL.md) · 查找能力 / Discover capabilities · randomseed713/cstack
- [`setup-cstack`](../skills/setup-cstack/SKILL.md) · 项目安装 / Project setup · randomseed713/cstack

### 仅供参考 (`reference_or_sanitize`)

- [`skillopt-sleep`](https://github.com/microsoft/SkillOpt/blob/588fa9cdd4cdae4746518a45e32cf505ca7ffd51/docs/sleep/README.md) · 离线回放与审核 / Offline replay · microsoft/SkillOpt
- [`upstream-refresh`](https://github.com/BBuf/AI-Infra-Auto-Driven-SKILLS/blob/a27c911b3cc855a900bd293f81b3cc86bd66eea8/update_prompt.md) · 上游经验提取 / Source review · BBuf/AI-Infra-Auto-Driven-SKILLS

### 禁止安装 (`excluded`)

- [`wechat-scroll-ocr`](https://github.com/BBuf/AI-Infra-Auto-Driven-SKILLS/blob/a27c911b3cc855a900bd293f81b3cc86bd66eea8/skills/wechat-scroll-ocr/SKILL.md) · 非工程内容 / Out of scope · BBuf/AI-Infra-Auto-Driven-SKILLS
- [`discussion-daily-digest`](https://github.com/BBuf/AI-Infra-Auto-Driven-SKILLS/blob/a27c911b3cc855a900bd293f81b3cc86bd66eea8/skills/discussion-daily-digest/SKILL.md) · 非工程内容 / Out of scope · BBuf/AI-Infra-Auto-Driven-SKILLS
- [`sglang-explainer-video`](https://github.com/BBuf/AI-Infra-Auto-Driven-SKILLS/blob/a27c911b3cc855a900bd293f81b3cc86bd66eea8/skills/sglang-explainer-video/SKILL.md) · 非工程内容 / Out of scope · BBuf/AI-Infra-Auto-Driven-SKILLS

## 异构硬件 / Hardware (`hardware`)

### 本地自研 (`authored`)

- [`infrastructure-migration`](../playbooks/infrastructure-migration.md) · 本地流程 · 跨硬件、框架与版本迁移 / Infrastructure migration · randomseed713/cstack

### 按需加载 (`on_demand`)

- [`rocm-doctor`](https://github.com/amd/skills/blob/4a2db88c434c4698c14c915fb70f260af4fd4963/skills/rocm-doctor/SKILL.md) · ROCm 环境诊断 / ROCm diagnostics · amd/skills
- [`cuda-to-xpu-migration`](https://github.com/intel/skills/blob/9e4025f3d8debce7390e70c691c50af96cdd7e16/skills/cuda-to-xpu-migration/SKILL.md) · 迁移 CUDA 到 Intel XPU / XPU migration · intel/skills
- [`xpu-runtime-preflight`](https://github.com/intel/skills/blob/9e4025f3d8debce7390e70c691c50af96cdd7e16/skills/xpu-runtime-preflight/SKILL.md) · XPU 运行环境 / XPU preflight · intel/skills
- [`npu-arch`](https://github.com/tile-ai/tilelang-ascend/blob/de7438b511cd2a28dfc8dd456f2ba0df0fe4c00d/.agents/skills/npu-arch/SKILL.md) · 昇腾硬件架构 / Ascend architecture · tile-ai/tilelang-ascend

## 算子开发 / Kernels (`kernel`)

### 本地自研 (`authored`)

- [`kernel-engineering`](../playbooks/kernel-engineering.md) · 本地流程 · 算子开发与验证 / Kernel engineering · randomseed713/cstack

### 按需加载 (`on_demand`)

- [`tilelang-op-profiling`](https://github.com/tile-ai/tilelang-ascend/blob/de7438b511cd2a28dfc8dd456f2ba0df0fe4c00d/.agents/skills/tilelang-op-profiling/SKILL.md) · 昇腾算子性能采集 / Ascend profiling · tile-ai/tilelang-ascend
- [`hip-kernel-optimization`](https://github.com/AMD-AGI/Apex/blob/ecfad4d74812b5825a8bb5adf4da5e8a01abf188/tools/skills/hip-kernel-optimization/SKILL.md) · HIP 算子调优 / HIP optimization · AMD-AGI/Apex
- [`cute-dsl-deprecation-migration`](https://github.com/NVIDIA/cutlass/blob/3608c7be74ef2b3e3710a14b732470a570fe33bb/skills/cute-dsl-deprecation-migration/SKILL.md) · CuTe DSL 迁移 / Deprecation migration · NVIDIA/cutlass
- [`triton-kernel-writing`](https://github.com/vllm-project/vllm/blob/f44aa3f3bc34fa2a67d46e48c1764f2bb2f7ae67/.agents/skills/triton-kernel-writing/SKILL.md) · vLLM 内核开发 / vLLM Triton kernels · vllm-project/vllm
- [`kernel-triton-writing`](https://github.com/NVIDIA/TensorRT-LLM/blob/e9ecd5733d6380cc6cdec691c2e0009c7e2f4b4c/.claude/skills/kernel-triton-writing/SKILL.md) · TRT-LLM 算子与精度 / Triton correctness · NVIDIA/TensorRT-LLM
- [`benchmark-kernel`](https://github.com/flashinfer-ai/flashinfer/blob/ffd1b7d303ac988d1a9666a22de87b18da7f314a/.claude/skills/benchmark-kernel/SKILL.md) · FlashInfer 算子计时 / CUPTI timing · flashinfer-ai/flashinfer
- [`kernel-microbenchmark`](https://github.com/vllm-project/vllm/blob/f44aa3f3bc34fa2a67d46e48c1764f2bb2f7ae67/.agents/skills/kernel-microbenchmark/SKILL.md) · 算子微基准 / Kernel microbenchmarks · vllm-project/vllm

## 编译与中间表示 / Compilers and IR (`compiler`)

### 按需加载 (`on_demand`)

- [`aoti-debug`](https://github.com/pytorch/pytorch/blob/773a356c99b9676a69a982613d2989ab8c709e9c/.agents/skills/aoti-debug/SKILL.md) · AOTInductor 排障 / AOTI debugging · pytorch/pytorch
- [`tir-test`](https://github.com/apache/tvm/blob/3102b6a2c33725669c0b13e76ea5cc926a10d287/.agents/skills/tir-test/SKILL.md) · TVM 编译器测试 / TIRx tests · apache/tvm
- [`gpu-aot-compatibility-review`](https://github.com/openxla/xla/blob/ba9861bbb51aa62025b54d05859448eefc5e560f/.agents/skills/gpu_aot_compatibility_review/SKILL.md) · GPU AOT 兼容性 / XLA compatibility · openxla/xla

## 数值精度 / Numerical accuracy (`numerics`)

### 本地自研 (`authored`)

- [`numerical-correctness`](../playbooks/numerical-correctness.md) · 本地流程 · 数值正确性与精度对齐 / Numerical correctness · randomseed713/cstack

### 按需加载 (`on_demand`)

- [`kernel-numerics-verifier`](https://github.com/pytorch/torchtitan/blob/dc6e0d78107bc6e2dba95e1cda7645e590e189fb/.claude/skills/kernel-numerics-verifier/SKILL.md) · 低精度算子前反向校验 / Kernel accuracy · pytorch/torchtitan
- [`numerics-debugging`](https://github.com/pytorch/torchtitan/blob/dc6e0d78107bc6e2dba95e1cda7645e590e189fb/.claude/skills/numerics_debugging/SKILL.md) · 模型数值分歧 / Numerical divergence · pytorch/torchtitan
- [`kl-consistency-test`](https://github.com/sgl-project/sglang/blob/6dd48fb054f02cd06f7e50ba8a4773e449f134e9/.agents/skills/kl-consistency-test/SKILL.md) · 预填充与解码一致性 / Prefill vs decode · sgl-project/sglang

## 框架与运行时 / Frameworks and runtimes (`framework`)

### 本地自研 (`authored`)

- [`infrastructure-investigation`](../playbooks/infrastructure-investigation.md) · 本地流程 · 基础设施调查与调用链追踪 / Infrastructure investigation · randomseed713/cstack

### 按需加载 (`on_demand`)

- [`cuda-streams`](https://github.com/pytorch/pytorch/blob/773a356c99b9676a69a982613d2989ab8c709e9c/.agents/skills/cuda-streams/SKILL.md) · 跨流张量生命周期 / Stream lifetime · pytorch/pytorch
- [`ort-test`](https://github.com/microsoft/onnxruntime/blob/c6246017710048deef8fa411959b293376ff2af5/.github/skills/ort-test/SKILL.md) · ONNX Runtime 测试 / ORT tests · microsoft/onnxruntime
- [`add-op-overload`](https://github.com/pytorch/pytorch/blob/773a356c99b9676a69a982613d2989ab8c709e9c/.agents/skills/add-op-overload/SKILL.md) · ATen 算子重载 / ATen overloads · pytorch/pytorch

## 端侧推理 / Edge inference (`edge`)

### 按需加载 (`on_demand`)

- [`binary-size`](https://github.com/pytorch/executorch/blob/f5107f00d0dd727ba69c554da8f32b79162134f8/.claude/skills/binary-size/SKILL.md) · 端侧体积优化 / Binary size · pytorch/executorch
- [`cortex-m`](https://github.com/pytorch/executorch/blob/f5107f00d0dd727ba69c554da8f32b79162134f8/.claude/skills/cortex-m/SKILL.md) · 微控制器部署 / Microcontrollers · pytorch/executorch
- [`edge-llm-accuracy-debugging`](https://github.com/NVIDIA/TensorRT-Edge-LLM/blob/29c57ac906e0fa58fdba28bc2e820681e79bd488/skills/edge-llm-accuracy-debugging/SKILL.md) · 端侧精度排查 / Edge accuracy · NVIDIA/TensorRT-Edge-LLM

## 模型接入 / Model integration (`model`)

### 本地自研 (`authored`)

- [`model-integration`](../playbooks/model-integration.md) · 本地流程 · 模型接入与验证 / Model integration · randomseed713/cstack

### 按需加载 (`on_demand`)

- [`adding-model-support`](https://github.com/NVIDIA-NeMo/Megatron-Bridge/blob/c935cf1354b6b5e953b5fddc2d031e6237374be6/skills/adding-model-support/SKILL.md) · 新模型接入 / Model integration · NVIDIA-NeMo/Megatron-Bridge
- [`model-bringup`](https://github.com/AI-Hypercomputer/maxtext/blob/0c79868c5ceffac013dc018a899ae7b9fd6b553c/.agents/skills/model-bringup/SKILL.md) · MaxText 模型接入 / Model bring-up · AI-Hypercomputer/maxtext
- [`add-or-fix-type-checking`](https://github.com/huggingface/transformers/blob/7244d1e8328506e650b7d40a28312dcf29d77594/.ai/skills/add-or-fix-type-checking/SKILL.md) · Transformers 类型检查 / Type checks · huggingface/transformers

## 分布式并行 / Distributed execution (`distributed`)

### 本地自研 (`authored`)

- [`distributed-debugging-workflow`](../playbooks/distributed-debugging-workflow.md) · 本地流程 · 分布式故障排查 / Distributed debugging · randomseed713/cstack

### 按需加载 (`on_demand`)

- [`nemo-mbridge-perf-moe-comm-overlap`](https://github.com/NVIDIA-NeMo/Megatron-Bridge/blob/c935cf1354b6b5e953b5fddc2d031e6237374be6/skills/nemo-mbridge-perf-moe-comm-overlap/SKILL.md) · 专家并行重叠 / MoE overlap · NVIDIA-NeMo/Megatron-Bridge
- [`fake_distributed_backend`](https://github.com/pytorch/torchtitan/blob/dc6e0d78107bc6e2dba95e1cda7645e590e189fb/.claude/skills/fake_distributed_backend/SKILL.md) · 逻辑 Rank 显存排查 / Simulated ranks · pytorch/torchtitan
- [`pytorch-fsdp2`](https://github.com/KalarisLabs/research-agent-skills/blob/b918146089702c5aff790769d86f83a5db5feade/skills/pytorch-fsdp2/SKILL.md) · 分片并行训练 / Fully sharded training · KalarisLabs/research-agent-skills

## 训练与微调 / Training and fine-tuning (`training`)

### 按需加载 (`on_demand`)

- [`maxtext-goodput`](https://github.com/AI-Hypercomputer/maxtext/blob/0c79868c5ceffac013dc018a899ae7b9fd6b553c/.agents/skills/maxtext-goodput/SKILL.md) · 训练有效时间 / Training goodput · AI-Hypercomputer/maxtext
- [`maxtext-remat-estimator`](https://github.com/AI-Hypercomputer/maxtext/blob/0c79868c5ceffac013dc018a899ae7b9fd6b553c/.agents/skills/maxtext-remat-estimator/SKILL.md) · 激活重计算 / Rematerialization · AI-Hypercomputer/maxtext
- [`mcore-determinism-debug`](https://github.com/NVIDIA/Megatron-LM/blob/9c48e9786aed7a7bfe1e716d8af14d9507b379d2/skills/mcore-determinism-debug/SKILL.md) · 确定性排查 / Determinism · NVIDIA/Megatron-LM
- [`train-sentence-transformers`](https://github.com/huggingface/skills/blob/b6c2970abe68217cdca8236c92c1cb82cbb1b0c7/skills/train-sentence-transformers/SKILL.md) · 句向量训练 / Sentence embeddings · huggingface/skills

### 仅供参考 (`reference_or_sanitize`)

- [`cuda-memory-management`](https://github.com/pytorch/pytorch/blob/773a356c99b9676a69a982613d2989ab8c709e9c/docs/source/notes/cuda.md) · 训练显存管理 / CUDA memory management · pytorch/pytorch
- [`training-checks`](https://github.com/pytorch/torchtitan/blob/dc6e0d78107bc6e2dba95e1cda7645e590e189fb/AGENTS.md) · 训练数值验收 / Training checks · pytorch/torchtitan

## 后训练 / Post-training (`post-training`)

### 按需加载 (`on_demand`)

- [`nemo-rl-auto-research`](https://github.com/NVIDIA-NeMo/RL/blob/368ae9df271391a84b89fcecedb3164ea6af5223/skills/nemo-rl-auto-research/SKILL.md) · 强化学习实验 / RL experiments · NVIDIA-NeMo/RL
- [`add-rollout-function`](https://github.com/THUDM/slime/blob/8ec3d9edd9d19ac08e989770dad502f9e3d4db89/.claude/skills/add-rollout-function/SKILL.md) · 扩展采样 / Rollout functions · THUDM/slime
- [`trl-training`](https://github.com/huggingface/skills/blob/b6c2970abe68217cdca8236c92c1cb82cbb1b0c7/skills/trl-training/SKILL.md) · TRL 后训练 / SFT and RL · huggingface/skills

### 仅供参考 (`reference_or_sanitize`)

- [`rl-resume`](https://github.com/pytorch/torchtitan/blob/dc6e0d78107bc6e2dba95e1cda7645e590e189fb/tests/rl/unit_tests/cpu/test_data.py) · 重放未确认样本 / Pending prompt replay · pytorch/torchtitan

## 转换与压缩 / Conversion and compression (`conversion`)

### 按需加载 (`on_demand`)

- [`parity-testing`](https://github.com/NVIDIA-NeMo/Megatron-Bridge/blob/c935cf1354b6b5e953b5fddc2d031e6237374be6/skills/parity-testing/SKILL.md) · 权重转换一致性 / Weight parity · NVIDIA-NeMo/Megatron-Bridge
- [`modelopt-quant-recipe-search`](https://github.com/NVIDIA/Model-Optimizer/blob/67f32919714f8861aef00c0fff25b010be9bbe48/skills/modelopt-quant-recipe-search/SKILL.md) · 量化方案搜索 / Quantization search · NVIDIA/Model-Optimizer

## 推荐与稀疏计算 / Recommenders and sparsity (`recsys`)

### 按需加载 (`on_demand`)

- [`sharding-stats`](https://github.com/meta-pytorch/torchrec/blob/548d12f0e1f08461989cac88603a3373c391aca7/torchrec/.claude/skills/sharding-stats/SKILL.md) · 分片与显存估算 / Embedding sharding · meta-pytorch/torchrec
- [`torch-perf-analysis`](https://github.com/NVIDIA/recsys-examples/blob/853205d1e356b796d150e0ec055958f5a1576af5/corelib/talos/skills/torch_perf_analysis/SKILL.md) · Talos 性能分析 / PyTorch trace analysis · NVIDIA/recsys-examples

## 推理引擎 / Inference engines (`inference`)

### 按需加载 (`on_demand`)

- [`model-microbenchmark`](https://github.com/vllm-project/vllm/blob/f44aa3f3bc34fa2a67d46e48c1764f2bb2f7ae67/.agents/skills/model-microbenchmark/SKILL.md) · 模型前向延迟 / Forward latency · vllm-project/vllm
- [`perf-torch-cuda-graphs`](https://github.com/NVIDIA/TensorRT-LLM/blob/e9ecd5733d6380cc6cdec691c2e0009c7e2f4b4c/.claude/skills/perf-torch-cuda-graphs/SKILL.md) · CUDA 图捕获 / Graph capture · NVIDIA/TensorRT-LLM
- [`perf-host-analysis`](https://github.com/NVIDIA/TensorRT-LLM/blob/e9ecd5733d6380cc6cdec691c2e0009c7e2f4b4c/.claude/skills/perf-host-analysis/SKILL.md) · 主机侧瓶颈 / Host bottlenecks · NVIDIA/TensorRT-LLM

## 在线服务 / Model serving (`serving`)

### 按需加载 (`on_demand`)

- [`triton-onnx-model-repository`](https://github.com/triton-inference-server/server/blob/46e033d3c1ee6b0cf83f4be07e20c25a946b791d/skills/triton-onnx-model-repository/SKILL.md) · 部署 ONNX / Triton Server deployment · triton-inference-server/server
- [`triton-pytorch-model-repository`](https://github.com/triton-inference-server/server/blob/46e033d3c1ee6b0cf83f4be07e20c25a946b791d/skills/triton-pytorch-model-repository/SKILL.md) · 部署 PyTorch / Triton model repository · triton-inference-server/server
- [`vllm-deploy-simple`](https://github.com/vllm-project/vllm-skills/blob/c99623410c1531148ff9b39fe1dcb27efbf4bf23/plugins/vllm-skills/skills/vllm-deploy-simple/SKILL.md) · 单机部署并测试 vLLM / Local vLLM deployment · vllm-project/vllm-skills
- [`vllm-bench-serve`](https://github.com/vllm-project/vllm-skills/blob/c99623410c1531148ff9b39fe1dcb27efbf4bf23/plugins/vllm-skills/skills/vllm-bench-serve/SKILL.md) · 在线压测 / Serving benchmark · vllm-project/vllm-skills
- [`aiperf-kube-sweep`](https://github.com/ai-dynamo/aiperf/blob/844871b2b294fe018b086d131876265c2134fa53/.agents/skills/aiperf-kube-sweep/SKILL.md) · 集群压测 / Kubernetes sweeps · ai-dynamo/aiperf

### 仅供参考 (`reference_or_sanitize`)

- [`triton-server-config`](https://github.com/triton-inference-server/server/blob/46e033d3c1ee6b0cf83f4be07e20c25a946b791d/docs/user_guide/model_configuration.md) · 模型服务配置 / Triton Server configuration · triton-inference-server/server

## 多模态 / Multimodal (`multimodal`)

### 按需加载 (`on_demand`)

- [`vllm-omni-test`](https://github.com/vllm-project/vllm-omni/blob/9a6e95f1633b39bacfd3268ec3b145e6b40b3212/.claude/skills/vllm-omni-test/SKILL.md) · 全模态测试 / Omni tests · vllm-project/vllm-omni
- [`diffusion-accuracy-test`](https://github.com/vllm-project/vllm-omni/blob/9a6e95f1633b39bacfd3268ec3b145e6b40b3212/.claude/skills/diffusion-accuracy-test/SKILL.md) · 扩散模型精度 / Diffusion accuracy · vllm-project/vllm-omni
- [`model-profiling`](https://github.com/sgl-project/sglang-omni/blob/74026cac87d37a0837073bdc1d2f9804ec45a023/.claude/skills/model-profiling/SKILL.md) · SGLang Omni 剖析 / Omni profiling · sgl-project/sglang-omni

## 分布式推理与缓存 / Disaggregated inference and KV cache (`kv-cache`)

### 按需加载 (`on_demand`)

- [`dynamo-kv-replay-parity`](https://github.com/ai-dynamo/dynamo/blob/742b682b14968190197d8b85fca05389fec0e2bb/skills/dynamo-kv-replay-parity/SKILL.md) · KV 回放一致性 / KV replay · ai-dynamo/dynamo
- [`lmcache-p2p-diagnose`](https://github.com/lmcache/LMCache/blob/9ed7e7dc761b104370320abc39db2b1fed5d06d3/.claude/skills/lmcache-p2p-diagnose/SKILL.md) · 缓存互传诊断 / P2P diagnostics · lmcache/LMCache
- [`vllm-prefix-cache-bench`](https://github.com/vllm-project/vllm-skills/blob/c99623410c1531148ff9b39fe1dcb27efbf4bf23/plugins/vllm-skills/skills/vllm-prefix-cache-bench/SKILL.md) · 前缀缓存压测 / Prefix cache · vllm-project/vllm-skills

## 容量与成本 / Capacity and cost (`capacity`)

### 本地自研 (`authored`)

- [`capacity-planning`](../playbooks/capacity-planning.md) · 本地流程 · 容量与成本规划 / Capacity planning · randomseed713/cstack

### 按需加载 (`on_demand`)

- [`aisim-gpu-selection-and-sizing`](https://github.com/NVIDIA/skills/blob/17cf38afce618a15d2210b89419ca3723cbfa1c7/skills/aisim-gpu-selection-and-sizing/SKILL.md) · 离线选卡 / GPU sizing · NVIDIA/skills
- [`hf-mem`](https://github.com/huggingface/skills/blob/b6c2970abe68217cdca8236c92c1cb82cbb1b0c7/skills/hf-mem/SKILL.md) · 显存需求 / Memory estimate · huggingface/skills
- [`aic-silicon-align`](https://github.com/ai-dynamo/aiconfigurator/blob/6cd6f9686ab7de6e8fb28171d6e350ee0aa4ed39/.claude/skills/aic-silicon-align/SKILL.md) · 预测和实测对齐 / Prediction vs measurement · ai-dynamo/aiconfigurator

## 数据处理与加载 / Data pipelines (`data`)

### 按需加载 (`on_demand`)

- [`dali-dynamic-mode`](https://github.com/NVIDIA/DALI/blob/33f841879105e1507eaba0f0114f670cca133653/skills/dali-dynamic-mode/SKILL.md) · 动态数据流水线 / DALI dynamic mode · NVIDIA/DALI
- [`huggingface-datasets`](https://github.com/huggingface/skills/blob/b6c2970abe68217cdca8236c92c1cb82cbb1b0c7/skills/huggingface-datasets/SKILL.md) · 数据集管理 / Dataset operations · huggingface/skills

## 特征与向量检索 / Features and retrieval (`retrieval`)

### 按需加载 (`on_demand`)

- [`feast-user-guide`](https://github.com/feast-dev/feast/blob/0108659c15e8b937fa3ca72feeea80ba5613d026/skills/feast-user-guide/SKILL.md) · 特征库与历史特征 / Feature store · feast-dev/feast
- [`faiss-contributing`](https://github.com/facebookresearch/faiss/blob/c6ec6b1ce6a6ace64bac6ac21673047184049525/.agents/skills/faiss-contributing/SKILL.md) · 向量库贡献 / FAISS contributions · facebookresearch/faiss

## 存储与恢复 / Storage and recovery (`storage`)

### 本地自研 (`authored`)

- [`checkpoint-recovery`](../playbooks/checkpoint-recovery.md) · 本地流程 · 检查点保存与恢复 / Checkpoint recovery · randomseed713/cstack

### 按需加载 (`on_demand`)

- [`nemo-mbridge-resiliency`](https://github.com/NVIDIA-NeMo/Megatron-Bridge/blob/c935cf1354b6b5e953b5fddc2d031e6237374be6/skills/nemo-mbridge-resiliency/SKILL.md) · 训练容错 / Training recovery · NVIDIA-NeMo/Megatron-Bridge

### 仅供参考 (`reference_or_sanitize`)

- [`dcp-resume`](https://github.com/pytorch/torchtitan/blob/dc6e0d78107bc6e2dba95e1cda7645e590e189fb/tests/unit_tests/cpu/components/data/test_dataset_checkpointing.py) · 数据恢复连续性测试 / DCP resume · pytorch/torchtitan
- [`orbax-bench`](https://github.com/google/orbax/blob/1768f296209b527ad761edd6f233d76c1c1c5f0a/checkpoint/orbax/checkpoint/_src/testing/benchmarks/checkpoint_manager_benchmark.py) · 保存恢复基准 / Orbax benchmark · google/orbax
- [`mlperf-storage`](https://github.com/mlcommons/storage/blob/c97cda22bb7136eb0608a1ce7d4a2e85759c0e06/ManPage.md) · 存储基准 / Storage benchmark · mlcommons/storage

## 网络与集合通信 / Interconnects and collectives (`communication`)

### 按需加载 (`on_demand`)

- [`dynamo-interconnect-check`](https://github.com/ai-dynamo/dynamo/blob/742b682b14968190197d8b85fca05389fec0e2bb/skills/dynamo-interconnect-check/SKILL.md) · 分离部署互联检查 / Fabric probes · ai-dynamo/dynamo
- [`ucx-development`](https://github.com/openucx/ucx/blob/4b5b6c9b79d9fdbf85fd673a411af29970ef8895/.agents/skills/ucx-development/SKILL.md) · 通信库开发 / UCX development · openucx/ucx
- [`nccl-tutorial`](https://github.com/NVIDIA/skills/blob/17cf38afce618a15d2210b89419ca3723cbfa1c7/skills/nccl-tutorial/SKILL.md) · 集合通信基础 / NCCL learning · NVIDIA/skills

### 仅供参考 (`reference_or_sanitize`)

- [`nccl-bandwidth`](https://github.com/NVIDIA/nccl-tests/blob/826b3e67e00e479cba37196806a5e310bf1adb20/doc/PERFORMANCE.md) · 带宽口径 / NCCL algbw vs busbw · NVIDIA/nccl-tests
- [`rccl-bandwidth`](https://github.com/ROCm/rocm-systems/blob/601e3ef95dcf980027959cfdfa83111a7f5258e9/projects/rccl-tests/doc/PERFORMANCE.md) · 带宽口径 / RCCL bandwidth · ROCm/rocm-systems

## 集群与调度 / Clusters and scheduling (`scheduling`)

### 按需加载 (`on_demand`)

- [`kai-pending`](https://github.com/kai-scheduler/KAI-Scheduler/blob/8d9ef6e3d6a9174602fe2041b5257ae6089e2373/.agents/skills/kai-pending/SKILL.md) · GPU 作业排队诊断 / KAI pending jobs · kai-scheduler/KAI-Scheduler
- [`kueue-who-preempted`](https://github.com/kubernetes-sigs/kueue/blob/bb9d0e8aba3c76c18967550aaecbdfb6e334f0fe/cmd/experimental/skills/kueue-who-preempted/SKILL.md) · Kueue 抢占归因 / Preemption · kubernetes-sigs/kueue
- [`validate-gpu-cluster`](https://github.com/NVIDIA/deepops/blob/a70b62b951e51900e78e213ab257217db08adbab/skills/validate-gpu-cluster/SKILL.md) · GPU 集群检查 / Cluster health · NVIDIA/deepops
- [`mcore-run-on-slurm`](https://github.com/NVIDIA/Megatron-LM/blob/9c48e9786aed7a7bfe1e716d8af14d9507b379d2/skills/mcore-run-on-slurm/SKILL.md) · Megatron 作业 / Slurm training · NVIDIA/Megatron-LM
- [`exec-remote-slurm`](https://github.com/NVIDIA/TensorRT-LLM/blob/e9ecd5733d6380cc6cdec691c2e0009c7e2f4b4c/.claude/skills/exec-remote-slurm/SKILL.md) · 远程作业 / Remote Slurm · NVIDIA/TensorRT-LLM
- [`skypilot`](https://github.com/skypilot-org/skypilot/blob/2be45296bd239ccb2513d99bdcaf857bd9c45978/agent/skills/skypilot/SKILL.md) · 多云作业 / Cross-cloud jobs · skypilot-org/skypilot

## 性能分析与基准 / Profiling and benchmarks (`profiling`)

### 本地自研 (`authored`)

- [`performance-analysis`](../playbooks/performance-analysis.md) · 本地流程 · 性能分析与瓶颈定位 / Performance analysis · randomseed713/cstack
- [`performance-optimization`](../playbooks/performance-optimization.md) · 本地流程 · 性能优化与收益验证 / Performance optimization · randomseed713/cstack

### 按需加载 (`on_demand`)

- [`rocprof-compute-roofline`](https://github.com/amd/skills/blob/4a2db88c434c4698c14c915fb70f260af4fd4963/skills/rocprof-compute-roofline/SKILL.md) · AMD 性能上限 / ROCm roofline · amd/skills
- [`linux-perf`](https://github.com/intel/skills/blob/9e4025f3d8debce7390e70c691c50af96cdd7e16/skills/linux-perf/SKILL.md) · CPU 剖析 / Linux perf · intel/skills
- [`perf-regression-cookbook`](https://github.com/NVIDIA/TensorRT-LLM/blob/e9ecd5733d6380cc6cdec691c2e0009c7e2f4b4c/.claude/skills/perf-regression-cookbook/SKILL.md) · 推理性能回归 / Inference regression · NVIDIA/TensorRT-LLM
- [`perf-instability-cookbook`](https://github.com/NVIDIA/TensorRT-LLM/blob/e9ecd5733d6380cc6cdec691c2e0009c7e2f4b4c/.claude/skills/perf-instability-cookbook/SKILL.md) · 推理性能抖动 / Latency instability · NVIDIA/TensorRT-LLM
- [`llm-torch-profiler-analysis`](https://github.com/BBuf/AI-Infra-Auto-Driven-SKILLS/blob/a27c911b3cc855a900bd293f81b3cc86bd66eea8/skills/llm-torch-profiler-analysis/SKILL.md) · 分析 PyTorch 轨迹 / Profiler traces · BBuf/AI-Infra-Auto-Driven-SKILLS
- [`collect-workloads`](https://github.com/flashinfer-ai/flashinfer-bench/blob/15618a67e8d7b7f49ca61b5ba3b9f26a876d0bee/.claude/skills/collect-workloads/SKILL.md) · 采集算子负载 / Trace collection · flashinfer-ai/flashinfer-bench

### 仅供参考 (`reference_or_sanitize`)

- [`aiperf-benchmark`](https://github.com/ai-dynamo/aiperf/blob/844871b2b294fe018b086d131876265c2134fa53/README.md) · 推理压测 / Inference benchmark · ai-dynamo/aiperf
- [`mlperf-loadgen`](https://github.com/mlcommons/inference/blob/a2d775dfc1a7a770f89ad32a179c4f7645e1f7e8/loadgen/README.md) · 推理负载发生器 / Load generation · mlcommons/inference

## 稳定性与可观测性 / Reliability and observability (`reliability`)

### 本地自研 (`authored`)

- [`production-incident`](../playbooks/production-incident.md) · 本地流程 · 生产故障分析与恢复 / Production incident · randomseed713/cstack

### 按需加载 (`on_demand`)

- [`debug-ima`](https://github.com/vllm-project/vllm/blob/f44aa3f3bc34fa2a67d46e48c1764f2bb2f7ae67/.agents/skills/debug-ima/SKILL.md) · 非法显存访问 / CUDA illegal memory access · vllm-project/vllm
- [`debug-distributed-hang`](https://github.com/sgl-project/sglang/blob/6dd48fb054f02cd06f7e50ba8a4773e449f134e9/.agents/skills/debug-distributed-hang/SKILL.md) · 多卡推理卡死 / Distributed inference hangs · sgl-project/sglang
- [`debug-training-logs`](https://github.com/NVIDIA-NeMo/Speech/blob/b0549637aee1d68647824b570604ba539047e905/.claude/skills/debug-training-logs/SKILL.md) · 仅限用户点名 / Explicit only · 分布式训练日志 / Training failures · NVIDIA-NeMo/Speech
- [`gke-ai-troubleshooting-tpu-mxla-hang`](https://github.com/google/skills/blob/618a63d15392ce228cbeb0d928c9cd7a951585a5/skills/cloud/gke-ai-troubleshooting-tpu-mxla-hang/SKILL.md) · GKE 多切片卡死 / TPU hangs · google/skills

### 仅供参考 (`reference_or_sanitize`)

- [`nvrx-attr`](https://github.com/NVIDIA/nvidia-resiliency-ext/blob/ac8b95600c3867ae3919bd54b26ec5b92d700274/src/nvidia_resiliency_ext/skills/nvrx-attr/SKILL.md) · 故障归因 / Failure attribution (含软链 / contains symlinks) · NVIDIA/nvidia-resiliency-ext
- [`distributed-debugging`](https://github.com/pytorch/pytorch/blob/773a356c99b9676a69a982613d2989ab8c709e9c/docs/source/distributed.md) · 分布式训练卡死与集合通信排障 / Distributed debugging · pytorch/pytorch

## 实验与评测 / MLOps and evaluation (`mlops`)

### 按需加载 (`on_demand`)

- [`mlflow-trace-analysis`](https://github.com/mlflow/skills/blob/e62d2b88750b9675c092fcc5cde0cfa8e19024d7/mlflow-trace-analysis/SKILL.md) · 跟踪与诊断 / Agent traces · mlflow/skills
- [`mlflow-evaluation`](https://github.com/mlflow/skills/blob/e62d2b88750b9675c092fcc5cde0cfa8e19024d7/mlflow-evaluation/SKILL.md) · 模型评测 / MLflow evaluation · mlflow/skills
- [`mlflow-agent-improvement`](https://github.com/mlflow/skills/blob/e62d2b88750b9675c092fcc5cde0cfa8e19024d7/mlflow-agent-improvement/SKILL.md) · 行为回归 / Agent regression · mlflow/skills

## 制品与供应链 / Artifact integrity (`supply-chain`)

### 按需加载 (`on_demand`)

- [`skillevaluator`](https://github.com/NVIDIA/SkillEvaluator/blob/48bd964a29b78b0b963ed44c0dceadbfa368ca4d/skills/skillevaluator/SKILL.md) · 技能质量评测 / Skill evaluation · NVIDIA/SkillEvaluator

### 仅供参考 (`reference_or_sanitize`)

- [`model-signing`](https://github.com/sigstore/model-transparency/blob/a8f6a4f143ac4b5da663d005f27f66b953d54dba/README.md) · 模型签名与验证 / Model signing · sigstore/model-transparency
