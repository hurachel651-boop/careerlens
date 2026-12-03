# CareerLens V0.1 架构方案

日期：2026-12-03。规划候选，替代此前 architecture.md 的无 PRD 假设；旧文件保留不覆盖。

## 分层与数据流

用户材料 → Intake（意图、输入、深度）→ 单一 Agent 按需加载三种研究模式 → 五类证据标注 → Verifier 核查 → Markdown 报告。

唯一源码目录计划为 skills/careerlens/。核心 SKILL.md 只承担入口与路由，详细方法放在 references/，版式放在 assets/markdown/。同一个 Agent 顺序承担分析和核验职责，不要求平台专属多 Agent 功能。

建议新增结构（尚未实现）：

```text
skills/careerlens/
  SKILL.md
  references/
    intake.md
    research-rules.md
    verification.md
    modes/job-decode.md
    modes/business-insight.md
    modes/career-explore.md
  assets/markdown/report.md
  schemas/report.schema.json
scripts/
  install.sh
  install.ps1
tests/
  fixtures/
  evals/
examples/
README.md
CHANGELOG.md
.gitignore
```

## 模块接口

| 模块 | 输入 | 输出 | 独立验证 |
| --- | --- | --- | --- |
| Intake | 请求与材料 | mode、depth、材料清单、未知项 | 明确请求、空请求、无法读取、后续模式请求 |
| Job Decode | 单份 JD 与证据 | 定位、解构、溯因、还原、提炼、延伸 | 职责覆盖对照及具体工作场景 |
| Business Insight | 公司/业务问题、JD 或材料 | 商业解释、流程、知识卡片 | 检查收入逻辑与卡片七项字段 |
| Career Explore | 方向或多份 JD | 职业矩阵、路径、迁移条件与限制 | 相同维度、样本关联、无确定性承诺 |
| Verifier | 草稿与证据清单 | 修正项、未解决限制、可交付结论 | 注入缺来源、假事实与模拟混淆样例 |
| Markdown 输出 | 已核验研究内容 | 统一章节、引用及不确定性说明 | 模板结构、链接、章节与引用一致性 |

## JSON 契约边界

按 §14 设计 report.schema.json：包含 schema_version、report_id、mode、depth、language、job、summary、sections、responsibilities、knowledge_cards、career_paths、sources、uncertainties、next_actions。
约束三种模式、三种深度、五类证据、来源编号与章节结构。未知字段允许 null。引用存在性等跨字段规则另外验证，不能误认为普通 Schema 自动解决所有语义问题。
V0.1 用结构化样例验证契约；Markdown 是正式输出，不建设 JSON 到四种格式的渲染引擎。不声称已经实现多格式内容一致性。若没有可用的完整 JSON Schema 校验器，标准库检查仅报告为有限检查，不能宣称通过完整 Schema 校验；新增依赖需先批准。

## 给产品负责人的技术解释

- **Skill 入口像接待台，模式文件像专业手册。** 用户只需描述需求，Agent 再读取相关手册，避免一个巨大提示词越来越难维护。
- **研究判断交给 AI，确定的规则交给检查。** AI 解释岗位，检查负责发现缺章节、坏引用和错误结构；自动检查不能证明商业判断正确。
- **JSON 是未来各版报告共用的数据底稿。** 本阶段先规定字段，不提前建设印刷厂。后续 PDF 和 HTML 可以从同一底稿生成。
- **一份源码供多个工具使用。** Codex App、VS Code 是开发入口；Skill 的宿主目标是 Codex 与 Claude Code。安装后的副本不作为另一份源码修改。
- **业务流程不要求固定工具。** 可以联网就查来源；不能联网就收缩结论范围。跨平台适配不等于强求每个宿主都具有相同工具。

## 安装及数据边界

安装脚本计划先预览目标、检查同名目录并在冲突时退出；不自动安装软件、使用 sudo、覆盖目录或推送。脚本测试仅安装到临时目录，真实用户目录安装另获许可。
报告和简历不得混入源码或示例，示例使用公开/模拟材料并注明性质。生产数据单独存储；本地保存不意味着模型推理完全离线。

## 双编辑器协作与回退

两个编辑器打开同一个项目目录，接续任务先读 PRD、当前需求与进度，再修改指定模块。避免两个 AI 同时改同一文件；切换时留下已改文件、验证结果和下一步。
建议实施时新增根目录 AGENTS.md 固化这些约定；当前不安装任何编辑器扩展。Git 初始化及分阶段提交作为后续环境步骤，尚未执行。没有 Git 时使用新文件与版本化草稿保留历史；回退不得删除用户文件或静默覆盖旧版本。
