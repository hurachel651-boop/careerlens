# JSON 契约（V0.1）

[report.schema.json](../schemas/report.schema.json) 为可选结构化研究约定，Markdown 为本版正式输出；尚无多格式渲染器。不得宣称 JSON 已自动转换为报告。

sections 中每个主张包含 kind、text、source_ids。JD 与 SOURCE 必须关联来源；推断说明依据，模拟明确性质。sources 使用唯一 id、title、locator、accessed_at、nature。内部引用有效性由 scripts/check_report.py 检查；它仅执行项目语义检查，不是通用 JSON Schema 实现。

未知 job 字段用 null；模式固定为 job-decode、business-insight、career-explore；depth 为 quick、standard、deep。未来不兼容改动需提升 schema_version。
