---
name: careerlens
description: Research job descriptions, explain business models and concepts, and compare career paths. 用于分析招聘 JD、岗位解构、公司商业洞察、职业方向和多岗位比较。V0.1 输出有证据标注的 Markdown 研究，不提供个人适配、简历优化或面试训练。
---

# CareerLens

从 JD 理解工作、商业与职业。维护一份跨宿主工作流；使用当前宿主可用的读取与检索能力，不假定固定工具名称。

## 入口与按需加载

先读 [intake](references/intake.md) 与 [研究规则](references/research-rules.md)。明确请求直接执行，无任务时才展示三个模式菜单。默认 Standard。

| 用户目标 | 加载 |
| --- | --- |
| 看懂岗位、实际职责、日常任务 | [岗位解构](references/modes/job-decode.md) |
| 公司如何赚钱、业务流程、专业概念 | [商业洞察](references/modes/business-insight.md) |
| 职业方向、岗位或行业比较、迁移路径 | [职业探索](references/modes/career-explore.md) |

组合任务仅加载涉及的模式，共用来源表；不得为演示完整性加载所有模式。Career Fit、Job Ready、Career Wiki 尚未实现；相关请求说明版本边界并提供可行的研究部分，不伪装完成。

## 研究与交付

1. 确认材料可读，提取事实并列出关键未知项；不因缺少个人画像阻止研究。
2. 按模式和深度研究；需要外部事实时使用可用检索能力，不能联网则明确降级。
3. 使用 JD、SOURCE、INFERENCE、SIMULATION、UNKNOWN 标注。重要主张逐项关联依据。
4. 依据 [Markdown 模板](assets/markdown/report.md) 整理结果；按模式选择相关章节，不填无意义空表。
5. 交付前读 [核验规则](references/verification.md)，修正可修正问题，保留未解决限制。

默认在对话输出 Markdown。用户要求保存时，写入用户指定的独立工作区，使用不冲突文件名，不覆盖历史文件，不默认保存到 Skill 源码。JSON 是可选结构化契约，见 [数据说明](references/data-contract.md)；不执行 PDF/HTML 渲染或自动知识归档。
