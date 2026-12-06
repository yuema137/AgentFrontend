# 可选小例子

这是虚构的执行说明，用来展示精确条件如何帮助 agent 避免错误。根据真实接口自行调整，不要为了照搬示例新增工具。

```markdown
# 导入到达时间

把观测 CSV 转换为模型输入。CSV 是按列组织的文本表格；字段定义以 `src/import_arrivals.py` 中的解析器为准。

每行必须包含站点标识和带 UTC 偏移量的到达时间，例如 `2026-01-01T08:00:00+08:00`。输出为指定运行目录下的 `arrival.json`，时间统一转换为 UTC，站点标识保持不变。

运行 `python -m tools.import_arrivals observations.csv --out run/arrival.json`。成功时，每条输入都恰好对应一条输出，时间没有歧义。用 `python -m tools.check_arrivals run/arrival.json` 检查。

缺少 UTC 偏移量属于输入错误。报告所在行并停止，不要用机器的本地时区猜测。
```

只保留真实存在的接口与约束。如果没有已知错误需要特别说明，就省略错误处理段落，不添加通用提醒来填充篇幅。
