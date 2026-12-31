# HS-MoE 版本变更记录

## 2026-12-31 · Repository snapshot

[Record checks](schema/check_records.py) validate both example formats and show why relabeling the example as a run fails. [Notes](RELEASE_NOTES.md#record-checks-2026-12-31)

[记录校验](schema/check_records.py)覆盖两版数据契约，并演示合成样例改成正式记录后缺失的五项信息。既有论文、实验状态和 v4.5.1 的引用信息均保留。

## v4.5.1（2026-12-09）

- Added a bilingual report index with the H1c slot count and first-round budget. 新增双语报告索引，明确 H1c 槽位与首轮预算口径。[Report index / 报告索引](report/v4.5/index.md)
- Added English and Chinese protocols for independently testing the central task constructor and method evolution, plus a review of primary studies and implementations. 新增两项独立假设的双语试验规约，记录六领域、四周纵向观察、五组同预算配对回放与外部能力归因。候选实验待执行。[English](report/v4.5/supplement/research.en.md) · [中文](report/v4.5/supplement/research.zh.md) · [Evidence / 证据](report/v4.5/supplement/evidence.md)
- Updated the bilingual entry pages and publishing guide with access to the supplement and the current citation. 更新双语首页和发布指南，提供增补入口和已公开的 v4.5 引用。[English](docs/publishing_guide.en.md) · [中文](docs/publishing_guide.md)

## v4.5（2026-12-08）

本版延续 v4.4 的双轨与双锚点设计，更新了首轮实验规约。项目尚无真实 GPU 训练或推理结果。确认性门槛、参数估算和外部论文结果均以 [v4.5 技术研究报告](HS-MoE_v4.5_技术研究报告.pdf) 为准。

- **Track A。** H4 将普通 RAG、单时点过滤和双时点 TKE 纳入配对影子回放，同时检查时间一致正确率、每千请求训练误触发与真实能力缺口召回。回放登记触发决策和实际开销，训练节省留待真实运行验收。见报告第 4 页。
- **Track B。** Qwen3-0.6B-Base 用于冒烟，Qwen3-1.7B-Base 用于算法粗筛。H1c 在同容量、同激活数条件下比较分层与平坦路由。H3 在等预算下比较固定配比、损失采样和持续能力误差反馈。训练次序、选择性解冻与联合校准另设对照。见报告第 5–6、9 页。
- **参数账本。** 按每个 SwiGLU 支路的 gate、up、down 三个无偏置投影核算，另计 8 槽门控。四层注入时，0.6B 和 1.7B 基座分别新增 12,615,680 和 25,231,360 个参数，含新增门控。见报告第 9 页。
- **候选池与原生 MoE。** H6a/b 与 H7 先做 CPU 和轨迹筛选，H8 用四格消融分别估计授权历史与并发交错的贡献。同一原生 MoE 快照上的推理容量与缓存分别验收，分别记录峰值 HBM、实际权重搬运字节和服务指标。H2 训练卸载另立试验。见报告第 7–10、12 页。
- **首轮预算。** 保留 48 GPU·h 上限。S0 先用 CPU 做参数、缓存轨迹和数据契约预检，再进入 6 GPU·h 的先导与资格阶段。S1 H1c、S2 H3、S3 H4、S4 原生 MoE 分别为 14、8、3、10 GPU·h，恢复、重跑与终测预留 7 GPU·h。H5 首轮为 0 GPU·h，正式生命周期对照另立预算。见报告第 11–12 页。
- **运行记录与验收。** 报告列出运行、数据与评估、执行与成本、变更与恢复的最小记录，并规定授权检查、灰度发布与回滚。首轮报告配对方向、一致性和缺失结果，确认阶段使用新密封集与功效分析。见报告第 13、16 页。
- **英文报告。** [英文 PDF](HS-MoE_v4.5_Technical_Report_EN.pdf)及[英文 Markdown](report/v4.5/technical-report.en.md)为主要阅读入口，章节和 PDF 页码与中文版对应。
