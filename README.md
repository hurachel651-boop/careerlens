# CareerLens · 岗位研究与求职准备

Understand the job. Understand the business. Shape your career.

V0.1 开发版：岗位解构、商业洞察、职业探索。用“定位 → 解构 → 溯因 → 还原 → 提炼 → 延伸”理解工作，默认 Standard 深度、Markdown 输出。

## 当前能力

- 岗位解构：职责、业务原因、场景、交付物、能力和发展条件。
- 商业洞察：价值链、业务流程、术语、工具与知识卡片。
- 职业探索：有样本依据的比较、迁移技能和可能路径。
- 五类信息标注与来源核验；无网络时降级，不补造公司事实。

PDF、HTML、个人适配、简历/面试、知识库均未实现。JSON 是数据契约，尚无多格式渲染器。未完成真实双宿主端到端验收；不要当作正式稳定发行版。

## 开发与验证

只需已有 Python 3 执行工程检查，无需 pip/npm 安装：

```sh
python3 -m unittest discover -s tests -v
python3 skills/careerlens/scripts/check_report.py examples/supply-chain/report.json
```

检查器只检查项目语义，不代替完整 JSON Schema 校验或事实核查。模型质量需要按 [人工验收](tests/evals/acceptance.md) 实测。

## 安装预览

源码唯一位置为 skills/careerlens/。以下命令默认只预览，不写入：

```sh
sh scripts/install.sh --platform codex
sh scripts/install.sh --platform claude
```

核对目标后显式添加 `--apply` 才复制。Codex 默认目标 ~/.agents/skills/careerlens，Claude 默认 ~/.claude/skills/careerlens；目标存在即失败，不覆盖、不自动升级、不安装依赖。宿主目录约定来自 PRD，实际发现能力尚待本机验证。
Windows 提供 `scripts/install.ps1 --platform claude` 包装器，尚未实测，需要 Python 命令可用。可用 `--target /临时目录/careerlens` 测试精确的新目录。

安装后在宿主中确认 Skill 可见，再尝试 `$careerlens 帮我研究这份 JD`（Codex）或 `/careerlens`（Claude Code）。这两种调用方式来自 PRD，当前未作为已验证结果。

## 试用材料与示例

- [供应链报告](examples/supply-chain/report.md)
- [跨行业比较](examples/career-comparison/report.md)
- [模拟测试材料](tests/fixtures/)

示例是开发参考输出，不代表真实公司信息或独立模型评估。截图、链接及招聘文件读取取决于宿主能力；不支持时请提供正文。无请求时显示三个模式菜单，明确请求直接研究。

## 开发协作与数据

Codex App 和 VS Code 打开同一仓库，遵循 [开发约定](AGENTS.md)，避免同时修改同一文件。每阶段独立本地提交；回退前先检查未提交改动，由 AI 解释影响后操作，不使用破坏性重置。

研究结果与简历放在源码之外的独立工作区。本地保存不等于模型推理离线，任务内容可能发送到宿主模型服务。发布前检查是否含个人资料。

许可证尚未由产品负责人选择；本项目以开源为目标，目前不声称已有开源许可，也未公开发布。
