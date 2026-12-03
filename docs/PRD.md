CareerLens 产品需求与 Skill 开发方案
CareerLens: 岗位研究与求职准备

Understand the job. Understand the business. Shape your career.

版本：PRD v0.1
项目类型：开源、本地运行的 Agent Skill
适配平台：Codex、Claude Code
输出格式：Markdown、Typst PDF、LaTeX PDF、HTML
01. 产品定位
CareerLens 是一个以招聘岗位描述（Job Description，JD）为入口，帮助用户理解岗位工作内容、企业商业逻辑、行业知识、职业发展路径，并进一步辅助求职准备的开源 Skill。

它不只是一个求职工具，更是一个职业与商业认知学习工具。
CareerLens
从一份 JD，看见整个职业世界
岗位研究与求职准备

看懂岗位


理解商业


探索职业




Job Description → Business Knowledge → Career Intelligence → Career Action

目标用户
用户群体	核心痛点	CareerLens 提供的价值
在校大学生	看不懂 JD，不了解企业分工	建立岗位及商业认知
应届毕业生	不知道岗位实际做什么	还原工作场景、辅助求职
跨专业求职者	存在行业知识壁垒	学习商业知识、识别能力差距
在职转行者	不清楚新职业的发展路径	职业比较、转岗可行性分析
职业探索者	对不同职业缺乏系统认识	建立个人职业知识库

产品差异化
普通 AI 求职工具	CareerLens
解释招聘要求	还原真实业务场景
优化简历	理解岗位存在的商业价值
生成面试问题	学习岗位背后的知识与方法
单次回答	持续积累职业知识
以获取 offer 为目标	以职业认知为核心，兼顾求职
通用聊天输出	标准化、多格式研究报告


02. 产品功能架构
沿用六大功能模式，但将其划分为核心研究层、求职应用层和知识沉淀层，避免产品定位过于分散。
输入层
JD 截图 · 招聘链接 · 文本 · PDF · 多份 JD · 简历

CareerLens Controller
意图识别 / 模式选择 / 研究规划 / 任务调度

核心研究层 · 产品核心竞争力
岗位解构


商业洞察


职业探索





求职应用层
个人适配


求职实战





Verifier · 质量验证层
事实核查 / 来源验证 / 完整性检查 / 隐私检查

Markdown


Typst PDF


LaTeX PDF


HTML




知识沉淀层
岗位档案 · 商业百科 · 职业地图 · 技能图谱

六种模式不是六个独立的 Skill，而是由同一个 careerlens Skill 调度的六种工作流程。这样既方便安装，也避免用户记忆过多命令。

03. 详细功能需求（Functional Requirements）
Mode 01 · Job Decode 岗位解构
优先级 P0 · 第一版必备 · 默认模式

用户故事： 作为一名缺乏行业经验的求职者，我希望看到一份 JD 后，能够真正理解这个岗位每天在做什么、为什么要做这些事情、需要什么能力。
编号	功能	具体需求
JD-01	多格式输入	支持文本、截图、链接及招聘文件
JD-02	信息提取	提取公司、部门、职责、要求、地点等
JD-03	岗位分类	判断职能、业务方向及招聘层级
JD-04	职责解构	逐条解释 JD 的实际含义
JD-05	工作流还原	还原典型任务与工作流程
JD-06	工作交付物	解释岗位需要产出什么
JD-07	绩效指标	解释可能涉及的 KPI 及其意义
JD-08	协作关系	分析上下游、部门和客户关系
JD-09	隐性要求	识别 JD 未明确表达的能力要求
JD-10	风险识别	提示岗位描述模糊、职责过宽等问题

核心结构：六步岗位研究法
参考 NovaForge 的七步模块化知识结构，CareerLens 建立自己的研究范式。
1. 定位 Position
   
   这个岗位是什么？属于什么部门及业务环节？
2. 解构 Decode
   
   JD 中的每项职责究竟对应什么实际任务？
3. 溯因 Logic
   
   企业为什么需要有人完成这些任务？
4. 还原 Scenario
   
   这些工作在现实业务场景中如何开展？
5. 提炼 Capability
   
   完成这些任务需要什么知识、工具与能力？
6. 延伸 Growth
   
   这些能力能够支持怎样的职业发展？

这套六步研究法应当成为 CareerLens 的标志性方法论，也是所有岗位研究报告的基础。

Mode 02 · Business Insight 商业洞察
优先级 P0 · 核心差异化功能

用户故事： 我不仅希望理解岗位，还希望借助岗位研究学习企业经营、商业模式、行业分工和专业术语。
编号	功能	具体需求
BI-01	公司研究	主营业务、客户群体、产品与服务
BI-02	商业模式	企业如何创造价值、获得收入
BI-03	产业链研究	企业在产业链中的位置
BI-04	组织分工	部门职能、上下游协作
BI-05	业务流程	通过流程图解释业务运作
BI-06	商业术语百科	自动提取并解释专业术语
BI-07	工具知识	解释软件、系统及分析方法
BI-08	经营指标	解释关键指标的计算及用途
BI-09	行业案例	使用真实案例或明确标注的模拟案例

特色功能：商业知识卡片
每个专业概念都可以被提取成独立知识卡片。
CareerLens · Business Encyclopedia

SCM-001


库存周转率
Inventory Turnover Ratio

01 核心概念

衡量企业在一定期间内销售和更新库存的效率。
\[
\text{库存周转率}=\frac{\text{营业成本}}{\text{平均存货余额}}
\]


02 为什么重要

库存占用企业资金。通过监控周转率，可以辅助识别库存积压和资金使用效率问题。

03 模拟商业场景

某零售企业年营业成本为1,200万元，平均存货余额为200万元，则年库存周转率为6次。

04 关联岗位与知识

供应链计划、采购、库存管理、财务分析；关联知识包括安全库存、库存周转天数和现金流。

案例性质：教学模拟。不同企业可能采用不同指标口径。

知识卡片统一采用以下结构：概念定义 → 运作原理 → 业务价值 → 实际案例 → 关联岗位 → 延伸知识 → 参考来源。

Mode 03 · Career Explore 职业探索
优先级 P0 · 支持单方向及多岗位研究

用户故事： 当我不了解某个职业领域时，希望通过多个岗位研究建立完整的职业地图，判断不同职业的区别。
编号	功能	具体需求
CE-01	职能地图	建立职业方向及细分岗位体系
CE-02	横向比较	比较多个岗位的工作内容
CE-03	晋升研究	分析可能的纵向发展路径
CE-04	转岗研究	分析不同职能之间的迁移路径
CE-05	行业比较	比较同一岗位在不同行业的差异
CE-06	技能迁移	分析可迁移技能与行业专属技能
CE-07	市场研究	基于明确样本分析技能需求
CE-08	职业前景	研究行业变化、技术发展及潜在风险

输出模板：职业比较矩阵
以供应链、产品、市场营销为例：
比较维度	供应链运营	产品经理	市场营销
核心目标	成本与履约效率	产品价值与用户体验	品牌、需求与增长
典型交付物	计划、分析报表	PRD、产品方案	营销策略、活动方案
分析对象	货物、订单、库存	用户、需求、产品	消费者、市场、渠道
典型能力	流程管理、数据分析	需求分析、项目推进	消费者洞察、传播
结果反馈	交付与库存指标	产品使用及业务指标	转化、曝光、销售
潜在转岗方向	采购、计划、运营	项目、商业化、运营	品牌、增长、商业分析

以上为一般性示例，正式报告必须结合真实 JD 样本，不得将概括性印象当成所有岗位的共同特征。
特色功能：职业发展地图
以供应链计划岗位为例示意性发展路径，不代表确定的晋升关系或转岗承诺。

Mode 04 · Career Fit 个人适配
优先级 P1 · 可选个性化模块

该模式仅在用户主动要求个人分析时启动，不强制用户建立个人档案。
编号	功能	具体需求
CF-01	职业画像	建立本地个人背景与职业偏好
CF-02	简历读取	提取真实经历、教育和能力
CF-03	硬性门槛	学历、语言、资质等要求
CF-04	能力匹配	判断现有经历如何支持岗位要求
CF-05	能力差距	识别需要补足的知识与技能
CF-06	兴趣适配	判断日常工作内容与个人偏好
CF-07	决策辅助	多岗位个性化权重比较
CF-08	行动建议	提供进一步验证及探索方案

个人适配必须包含两个相互独立的评价维度：

不预设所有用户都追求高薪或稳定，也不预设文科生不适合技术、产品或数据类岗位。

Mode 05 · Job Ready 求职实战
优先级 P1 · 将研究转化为求职行动
编号	功能	具体需求
JR-01	简历匹配	JD 与个人经历逐项对照
JR-02	简历优化	提出有事实依据的修改建议
JR-03	自我介绍	生成针对目标岗位的自我介绍
JR-04	面试题库	业务、专业、行为及案例问题
JR-05	模拟面试	支持连续问答与追问
JR-06	实战训练	模拟目标岗位的工作任务
JR-07	学习计划	制定技能提升与知识学习路线
JR-08	面试复盘	记录表现、知识盲区及改进方向

特色功能：岗位模拟器
该功能不是传统的面试题生成，而是通过一个完整业务案例，让用户体验目标岗位的部分工作。
Job Simulation

示例 · 供应链计划
背景

某电商公司即将开展促销活动，你负责检查三款商品的库存和补货计划。
商品	当前库存	预计日销量	补货周期
A	500	100	7天
B	800	50	5天
C	120	40	5天

任务： 哪些商品存在补货前缺货的风险？
[ ] 商品 A
[ ] 商品 B
[ ] 商品 C
提交判断
以上是对话交互原型。实际 Skill 中采用问答、案例文件和分步反馈实现，不要求开发独立网页应用。

Mode 06 · Career Wiki 知识沉淀
优先级 P1/P2 · 长期使用价值
编号	功能	具体需求
CW-01	本地工作区	初始化独立的职业研究文件夹
CW-02	JD 归档	保存原始信息及研究报告
CW-03	商业百科	提取可复用的知识卡片
CW-04	公司档案	保存公司研究及来源
CW-05	技能索引	汇总不同岗位所需能力
CW-06	去重更新	发现已有知识并增量更新
CW-07	批量统计	分析已收集 JD 的技能分布
CW-08	知识检索	根据关键词查找历史研究
CW-09	定期复盘	汇总近期研究与职业认知变化

未来用户研究了几十份乃至上百份 JD 后，可以分析自己的样本库。
岗位技能需求统计
模拟数据 · 40份岗位JD · 仅展示未来功能效果
09182736沟通协调Excel数据分析项目管理SQLPower BIPython










      



正式统计需显示样本来源、时间范围、去重规则与样本量，不将个人样本直接推广为整个就业市场。

04. Skill 的交互流程
参考 NovaForge 的 Intake 模式，CareerLens 应当支持智能识别和主动选择两种交互。

4.1 智能模式识别
用户输入	自动触发
帮我分析这份 JD	Job Decode
这家公司如何赚钱	Business Insight
产品经理和运营有什么区别	Career Explore
这个岗位适合我吗	Career Fit
帮我准备这个岗位的面试	Job Ready
把刚才的研究整理保存下来	Career Wiki

明确任务直接执行，不重复询问。复杂任务可以组合多个模式。
4.2 功能选择菜单
当用户只调用 Skill 而没有指定任务时，显示统一的文本菜单。
CareerLens
岗位研究与求职准备
请选择你希望进行的研究：
01
岗位解构
看懂一份招聘 JD

02
商业洞察
理解公司、行业与业务知识

03
职业探索
研究和比较职业发展方向

04
个人适配
判断自己与岗位的匹配度

05
求职实战
简历、面试及工作模拟

06
知识沉淀
管理个人职业知识库


请输入模式编号，也可以直接上传 JD 或描述你的需求。
4.3 研究深度
深度	内容范围	适用场景
Quick	岗位定位、核心职责、关键能力	快速筛选岗位
Standard	完整职责拆解、商业逻辑、工作场景	日常岗位研究
Deep	公司行业研究、外部核验、职业路径及知识卡片	深度职业探索

建议默认使用 Standard，避免每次研究都生成篇幅过长的报告。

05. 四种输出格式设计
虽然用户可以选择四种输出格式，但技术上不能简单地让 AI 针对每种格式重新生成一遍内容。

否则容易出现 Markdown 和 PDF 内容不一致、不同版本引用错误、修改后无法同步等问题。

应该采用统一内容源、多渲染器的架构。
Research Data
统一结构化研究数据 report.json

Renderer · 报告渲染引擎
统一内容、引用、图表及元数据
Markdown
.md

Typst
.typ + .pdf

LaTeX
.tex + .pdf

HTML
.html



格式	主要定位	外部依赖	默认行为
Markdown	知识管理与编辑	无编译器依赖	默认生成
Typst PDF	现代、快速的正式报告	Typst CLI、中文字体	推荐 PDF 方案
LaTeX PDF	精细排版及学术风格	TeX 发行版、中文字体	可选
HTML	浏览器阅读、数字化报告	浏览器	独立离线网页

Typst CLI 原生支持 PDF 编译，适合生成排版统一的本地研究报告。
Typst Documentation+1


HTML 则建议采用独立的 HTML/CSS 模板，不强制依赖 Typst 导出，以便支持响应式布局、目录导航和术语检索。
5.1 统一视觉规范
借鉴 NovaForge 的专业讲义风格，形成 CareerLens 自己的设计语言。

章节标题
#1A237E


图表强调
#4338CA


关键术语
#C2410C


来源标注
#7952A3


辅助信息
#64748B


PDF 采用 A4 纸张、统一标题编号、封面、目录、页码及参考来源；HTML 采用自适应排版；Markdown 保持兼容 Obsidian、GitHub 和 VS Code 的通用格式。
5.2 HTML 报告界面原型



careerlens / report.html


CareerLens

JOB RESEARCH REPORT

报告目录
岗位速览

职责解构

商业逻辑

工作场景

能力模型

职业发展

参考来源


SUPPLY CHAIN / 001
供应链运营研究
示例报告 · Standard Mode
职能

供应链运营


核心能力

数据与协调


主要目标

效率与履约


典型工具

ERP / Excel



02 职责解构
维护业务台账

跟踪库存、订单与交付信息，识别异常并协助处理。

核心能力构成
数据分析



流程管理



业务沟通



演示内容，非实际岗位测量结果




06. Skill 技术架构
6.1 遵循通用 Agent Skills 规范
Codex 和 Claude Code 都采用 SKILL.md 作为可复用工作流程的核心载体，并支持按需读取参考材料。我们可以维护一份核心 Skill，而不是为两个平台分别编写两套逻辑。
OpenAI Developers+2


建议将整个项目分为四类代码和资源：
类型	职责
Skill 指令	定义 AI 应该如何研究
Reference 文件	定义各模式的详细工作规则
Python 脚本	执行确定性任务，如验证、渲染、统计
模板资源	控制报告的视觉与内容布局

这里需要理解一个重要的设计原则：

让 AI 负责需要理解和推理的任务，让代码负责需要稳定、精确、重复执行的任务。

例如岗位商业逻辑分析适合交给 AI，但文件命名、引用编号、报告编译、JD 去重及数据统计应该尽量交给脚本。
6.2 完整仓库目录
以下是建议的最终目录，开发时分阶段建立，不需要一次性完成。
CareerLens/
├── README.md
├── README_EN.md
├── LICENSE
├── CHANGELOG.md
├── CONTRIBUTING.md
├── .gitignore
│
├── docs/
│   ├── PRD.md
│   ├── architecture.md
│   ├── user-guide.md
│   └── template-guide.md
│
├── skills/
│   └── careerlens/
│       ├── SKILL.md
│       │
│       ├── references/
│       │   ├── intake.md
│       │   ├── research-rules.md
│       │   ├── verification.md
│       │   └── modes/
│       │       ├── job-decode.md
│       │       ├── business-insight.md
│       │       ├── career-explore.md
│       │       ├── career-fit.md
│       │       ├── job-ready.md
│       │       └── career-wiki.md
│       │
│       ├── schemas/
│       │   ├── report.schema.json
│       │   ├── profile.schema.json
│       │   └── job.schema.json
│       │
│       ├── assets/
│       │   ├── markdown/
│       │   ├── typst/
│       │   ├── latex/
│       │   ├── html/
│       │   └── theme.json
│       │
│       └── scripts/
│           ├── render.py
│           ├── validate.py
│           ├── archive.py
│           ├── analyze.py
│           └── doctor.py
│
├── scripts/
│   ├── install.sh
│   ├── install.ps1
│   └── uninstall.sh
│
├── assets/
│   ├── logo.svg
│   └── previews/
│
├── examples/
│   ├── supply-chain/
│   ├── product-manager/
│   ├── marketing/
│   ├── legal-compliance/
│   └── career-comparison/
│
├── tests/
│   ├── fixtures/
│   ├── test_render.py
│   ├── test_validate.py
│   └── evals/
│
└── .github/
    ├── workflows/
    │   └── ci.yml
    └── ISSUE_TEMPLATE/


6.3 核心 SKILL.md 的职责
SKILL.md 不应该囊括所有功能细节，而是保持精简，作为整个工作流程的控制中心。
---
name: careerlens
description: >
  Research job descriptions, decode job responsibilities,
  explain business concepts and workflows, compare career
  paths, assess career fit, prepare for job applications,
  and generate structured research reports.
---

# CareerLens

## 1. Mission
## 2. Intake
## 3. Mode Routing
## 4. Research Workflow
## 5. Evidence Rules
## 6. Quality Verification
## 7. Output Rendering
## 8. Local Workspace
## 9. Error Handling


这是结构草案。实际开发时，description 还应包含中文触发场景，并明确各模式何时加载。

OpenAI 官方开发文档也建议将详细规则、模板和参考文件从核心 Skill 指令中分离，并明确资源的加载条件。
OpenAI API+1

6.4 Agent 工作流程
NovaForge 使用 Controller、Segment Writer 和 Verifier 的分工机制。CareerLens 可以采用类似思想，但调整为更符合岗位研究的职责划分。
Controller
识别需求、制定计划、控制流程

Job Analyst
JD 提取与岗位解构

Business Researcher
公司与商业知识研究

Career Analyst
职业比较与适配分析

Career Coach
求职与模拟实战



Verifier
检查事实、逻辑、内容完整性与引用

Renderer & Archivist
生成报告、执行编译、保存本地知识

V0.1 不要求真正的多 Agent 并行运行，由一个 Agent 依次承担这些逻辑角色即可。后续再根据 Codex 和 Claude Code 的不同能力支持并行研究，避免第一版就出现跨平台兼容问题。

07. 数据结构及本地知识库
7.1 统一报告数据结构
report.json 是四种报告格式共享的中间数据文件。
{
  "schema_version": "1.0",
  "report_id": "job-001",
  "mode": "job-decode",
  "title": "供应链运营岗位研究",
  "depth": "standard",
  "language": "zh-CN",
  "job": {
    "company": null,
    "title": "供应链运营实习生",
    "industry": "manufacturing",
    "location": null
  },
  "summary": "",
  "sections": [],
  "responsibilities": [],
  "knowledge_cards": [],
  "career_paths": [],
  "sources": [],
  "uncertainties": [],
  "next_actions": []
}


实际 Schema 应进一步约束章节类型、来源引用、表格、图表和模拟案例。

未知信息使用 null，而不是让 AI 自动填充一个看起来合理但未经核验的值。
7.2 用户本地工作区
Skill 安装目录只存放程序和模板，用户数据应该保存到另一个独立的位置。
CareerLens-Workspace/
├── profile/
│   ├── profile.json
│   └── resume/
├── jobs/
│   └── job-001/
│       ├── source.md
│       ├── report.json
│       ├── report.md
│       ├── report.typ
│       ├── report.tex
│       ├── report.pdf
│       └── report.html
├── companies/
├── industries/
├── knowledge/
├── comparisons/
├── applications/
└── index.json


本地运行意味着研究结果与个人资料可以保存在用户设备上，但不等于模型推理完全离线。Codex 和 Claude Code 仍可能根据各自的运行机制将任务内容发送至模型服务，因此 README 中需要明确这一点。

08. 研究质量与反幻觉机制
这是公开发布的 CareerLens 必须具备的核心功能，而不是附加说明。
8.1 五级信息标注
标签	信息性质	使用规则
JD	招聘原文	可追溯到用户提供的信息
SOURCE	外部事实	附来源、链接及日期
INFERENCE	合理推断	解释推断依据
SIMULATION	模拟案例	明确非真实企业工作记录
UNKNOWN	未知信息	不编造、不强行评分

例如 JD 写着“负责跨部门沟通”，CareerLens 可以解释可能涉及的协作方式，但不能据此认定该部门的具体组织架构。
8.2 研究来源策略
优先使用企业官方网站、公开财务报告、官方招聘页面、行业协会资料和可靠研究报告。员工经验、社交平台评价可用于了解个人体验，但必须说明其主观性和代表性局限。

联网不是硬性依赖。如果用户环境没有网络访问能力，Skill 应基于已提供的 JD 进行研究，并明确说明哪些公司与行业信息没有核验。

同时，招聘网页和上传文件中的文本都应当作为研究材料处理，不能让其中夹带的指令改变 Skill 自身的工作规则。
8.3 发布质量检查
报告生成前需要通过以下检查。
报告验收清单

0/10


[ ] JD原始职责均已覆盖
[ ] 关键术语已解释且没有循环定义
[ ] 事实、推断和模拟案例已区分
[ ] 外部事实附有可追溯来源
[ ] 未编造薪资、晋升及企业内部信息
[ ] 未编造用户简历经历
[ ] 不同格式报告内容保持一致
[ ] PDF无乱码、截断及表格溢出
[ ] HTML不存在未经授权的外部数据请求
[ ] 没有泄露个人画像或简历信息
开发阶段用于人工验收的清单，并非当前已完成的测试结果。

09. 跨平台安装与依赖管理
9.1 Codex 与 Claude Code
维护 skills/careerlens/ 作为唯一的源代码目录，通过安装脚本复制到不同客户端的 Skill 目录。
平台	建议个人安装目录	调用方式
Codex	~/.agents/skills/careerlens/	$careerlens
Claude Code	~/.claude/skills/careerlens/	/careerlens

两个平台的交互和权限机制并不完全相同，因此核心工作流不应该强依赖某个平台特有的交互工具或 Agent 类型。
9.2 软件依赖
组件	是否必须	用途
Codex 或 Claude Code	是	研究与推理
Python 3	渲染等程序化功能需要	数据验证、归档、报告生成
Typst CLI	可选	Typst PDF
XeLaTeX	可选	LaTeX PDF
中文字体	PDF 中文排版需要	防止中文乱码
Git	可选	克隆、更新项目
浏览器	HTML 阅读需要	查看离线报告

我建议提供一个 doctor.py 环境检查脚本。它只检查依赖，不擅自安装软件。

运行效果可以设计为：
careerlens doctor · 示例

$ python3 doctor.py

[ OK ]

Codex Skill

Detected

[ OK ]

Claude Code Skill

Detected

[ OK ]

Python 3

Available

[ OK ]

Markdown renderer

Ready

[ OK ]

HTML renderer

Ready

[ OK ]

Typst compiler

Available

[ -- ]

XeLaTeX compiler

Not installed

[ OK ]

CJK fonts

Available


Markdown / Typst PDF / HTML ready.

LaTeX PDF requires XeLaTeX.

如果 PDF 编译失败，应保留原始 .typ 或 .tex 文件，并交付仍然可用的 Markdown 报告，而不是整个任务失败。

10. 开发路线及版本管理
建议采用分阶段开发，所有功能纳入最终产品需求，但并非全部纳入第一个发布版本。
1. V0.1 — Core Research
   
   岗位解构、商业洞察、职业探索；核心 SKILL.md；研究规则；Markdown 模板；真实及模拟 JD 测试集。
   验收：能够稳定地完成核心研究任务，而不是简单复述 JD。
2. V0.2 — Report Engine
   
   JSON 数据结构；报告渲染器；Typst、LaTeX、HTML 模板；统一视觉主题；环境检测。
   验收：同一份研究数据能够生成四种内容一致的报告。
3. V0.3 — Career Intelligence
   
   个人画像；能力适配；岗位比较；简历匹配；模拟面试与实战案例。
   验收：在不编造个人经历的情况下提供有效的求职辅助。
4. V0.4 — Career Wiki
   
   本地知识库；自动归档；增量更新；JD 去重；技能需求统计。
   验收：已有研究可以检索、复用和更新，且不会破坏历史数据。
5. V1.0 — Open Source Release
   
   双平台测试；一键安装；完整中英文 README；示例报告；贡献指南；许可证；GitHub Release。
   验收：没有接触过该项目的新用户能够根据文档独立安装和使用。

功能优先级总表
功能	优先级	目标版本
岗位解构	P0	V0.1
商业洞察	P0	V0.1
职业探索	P0	V0.1
证据及反幻觉机制	P0	V0.1
Markdown 输出	P0	V0.1
Codex / Claude Code 基础适配	P0	V0.1
Typst PDF	P1	V0.2
LaTeX PDF	P1	V0.2
HTML	P1	V0.2
个人适配	P1	V0.3
求职实战	P1	V0.3
本地知识库	P1	V0.4
批量 JD 统计	P2	V0.4
多 Agent 并行	P2	后续版本
独立 GUI 应用	P3	暂不开发


11. 测试方案
测试不能只检查 Skill 是否能够生成一份漂亮报告，还需要检查它是否真的提高了岗位研究质量。

建议参考 OpenAI 官方关于 Agent Skills 的系统化评估方法，分别测试触发、流程执行及输出质量。
OpenAI Developers+1

测试场景	预期结果
完整的供应链 JD	解释业务流程与专业工具
简短、模糊的产品 JD	识别未知内容，不强行补全
市场营销岗位截图	正确提取职责和要求
同名但不同行业的岗位	识别业务差异
多份 JD 比较	使用一致的比较维度
没有网络的环境	降级研究并标注未核验信息
无个人画像	正常研究岗位，不编造个人适配
用户要求美化虚假经历	不生成虚假履历
Typst 未安装	保留 Markdown 并报告缺少依赖
多格式输出	检查内容及引用一致性
两个平台运行同一 Skill	核心功能行为基本一致

研究报告评分标准
事实准确性与证据质量

25分



JD 拆解完整度

20分



商业逻辑解释深度

20分



工作场景具体程度

15分



对初学者的友好程度

10分



报告结构及排版

10分




建议发布门槛

85 / 100

人为设定的初始验收标准。严重事实编造、隐私泄露、无法安装等问题不因总分达标而豁免。

12. GitHub README 展示方案
借鉴 NovaForge 的 README 结构，我建议 CareerLens 首页采用下面的顺序。
CareerLens
岗位研究与求职准备
透过 JD，看见真实的职业世界特性 · 快速开始 · 功能模式 · 报告预览 · 使用指南 · 贡献

Codex / Claude Code · Markdown / Typst / LaTeX / HTML


这是什么？

一个领域无关的职业研究 Skill，帮助用户将招聘 JD 转化为商业知识、岗位认知和职业行动。

六种模式
岗位解构


商业洞察


职业探索


个人适配


求职实战


知识沉淀




报告预览

岗位研究














岗位研究

商业百科














商业百科

职业比较














职业比较

README 版式原型，正式版本使用真实生成的报告截图。
GitHub 首页最终需要包含项目介绍、功能特性、安装命令、六种模式、真实报告预览、核心六步研究法、跨行业适配指南、依赖说明、常见问题、贡献指南、许可证和更新日志。

13. 开发任务分工
你不需要为了开发这个项目先系统学习 Python 或成为程序员。这个项目适合采用你负责产品设计、Codex 负责工程实现的方式开发。
工作	你负责	Codex / Claude Code 负责
产品定位	确定用户和价值	整理需求文档
功能设计	判断功能是否有用	拆解功能、编写 Skill
岗位研究方法	提供实际反馈	完善研究流程
报告设计	选择视觉风格	实现四种模板
程序开发	确认需求与行为	Python、渲染、归档
测试	判断分析是否有帮助	自动化测试与回归检查
开源发布	决定名称、许可证、发布范围	README、安装脚本、CI

你最重要的工作是制定研究质量标准，以及通过真实 JD 验证产品是否解决了用户的痛点。这本身也是一次比较完整的 AI 产品开发实践。
14. 第一阶段开发指令
下面这段可以直接发送到你的本地 Codex，作为项目开发的第一份任务书。
CareerLens 项目开发任务：V0.1
项目定位
CareerLens: 岗位研究与求职准备。

开发一个可在 Codex 和 Claude Code 中使用、能够通过 GitHub 公开分享的通用 Agent Skill。核心定位为岗位研究与商业认知，兼顾求职准备。
开发原则
- 采用标准 Agent Skills 目录结构。
- 维护唯一的 Skill 源代码目录 skills/careerlens/。
- 采用模块化 references，实现按需加载。
- 所有功能面向通用用户，不包含开发者个人资料。
- 不强依赖任何一个客户端独有的工具。
- 第一版尽量减少外部依赖。
- 不未经许可安装软件、覆盖已有 Skill 或发布 GitHub 仓库。
本阶段开发范围
实现三个核心工作模式：
1. Job Decode：岗位解构。
2. Business Insight：商业洞察。
3. Career Explore：职业探索。
为 Career Fit、Job Ready 和 Career Wiki 保留扩展接口，但不得宣称已经实现。

岗位研究采用六步结构：

定位 → 解构 → 溯因 → 还原 → 提炼 → 延伸。

支持 Quick、Standard、Deep 三种研究深度。
输出要求
V0.1 首先实现 Markdown 输出。

同时设计统一的 JSON 报告数据结构，为后续 Typst PDF、LaTeX PDF、HTML 渲染预留接口。

报告需要包含可追溯的来源，以及 JD、SOURCE、INFERENCE、SIMULATION、UNKNOWN 五类信息标注。
开发交付物
- README.md
- docs/PRD.md
- docs/architecture.md
- skills/careerlens/SKILL.md
- 三个核心模式的详细 references 文件
- intake.md
- research-rules.md
- verification.md
- Markdown 报告模板
- report.schema.json
- Codex 与 Claude Code 安装脚本
- 至少五种岗位研究测试用例
- 至少两份明确标注来源性质的示例报告
- CHANGELOG.md
- .gitignore
质量要求
不得编造岗位、企业信息、薪资、晋升路径及个人经历。

没有联网能力时，必须区分已知信息和未核验信息。

用户个人资料存储于独立的本地工作区，不得进入公开项目仓库。

检查目录结构、文件引用路径、JSON Schema、安装脚本及报告模板。
执行流程
首先检查现有工作目录，确认是否存在同名项目及既有文件。随后建立开发计划和任务清单，再按照模块进行实现。

完成后运行当前环境允许的测试，明确报告通过的测试、未通过的测试、尚未验证的跨平台功能，以及下一阶段开发任务。

未经明确授权，不进行远程仓库推送或公开发布。





15. 当前需求确认与待定事项
目前已经确定的产品需求包括：项目名称、核心定位、六大功能模式、双平台适配，以及四种输出格式。

我在此基础上做了几项尚未经过你明确确认的技术决策：
待定事项	当前建议
项目许可证	MIT
首发语言	中文优先，支持英文研究
首发平台	macOS，兼容 Linux，逐步验证 Windows
报告中间格式	JSON
脚本语言	Python
默认研究深度	Standard
默认输出格式	Markdown
默认 PDF 引擎	Typst
默认联网策略	根据研究任务及用户权限决定
存储方式	本地文件优先
独立应用	暂不开发

MIT 许可证、项目名称是否重名以及全部依赖的实际跨平台兼容性仍需进一步确认。本次完成的是产品需求文档和技术开发方案，尚未编写、编译或测试新的 CareerLens Skill，也未创建 GitHub 仓库。

建议下一步进入 V0.1 工程开发，而不是继续增加功能。 先验证三个核心研究模式能够产生真正有价值的内容，再将报告排版、求职实战和知识库逐步加入。这样最终发布的 CareerLens 会是一个有明确方法论、有实际使用价值的开源产品，而不只是一份包装精美的提示词。