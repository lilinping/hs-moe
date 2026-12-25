# HS-MoE v4.5 · 分层流式混合专家模型

[English](README.md)

[![Zenodo v4.5.1 DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24991529.svg)](https://doi.org/10.5281/zenodo.24991529)

LILINPING · 双轨验证与分阶段实验规约

v4.5.1 发布包新增中英研究增补、报告索引与证据复核。主报告及其引用沿用 v4.5。[v4.5.1 Release](https://github.com/lilinping/hs-moe/releases/tag/v4.5.1)

项目尚无真实 GPU 训练或推理结果。报告中的数字分别来自参数估算、预注册建议门槛和注明来源的外部实验。48 GPU·h 是首轮工程粗筛上限。确认性试验使用新密封集，并单独做功效分析和预算。

## 从一个研究问题开始

若要复核某一项设计是否值得实验，先从[假设表](report/v4.5/hypotheses.md)选一条假设，记下对照组和可否定它的结果。再按 [S0 清单](docs/S0_checklist.md)检查前提，最后从[报告索引](report/v4.5/index.md)找对应协议。复现实验请把实测值、估算值和预先设定的门槛分列。

引用增补材料时使用 [v4.5.1 DOI](https://doi.org/10.5281/zenodo.24991529) 或 [BibTeX](HS-MoE-v4.5.1.bib)。引用原始协议或数据约定时使用 [CITATION.cff](CITATION.cff) 中的 v4.5 主报告条目。

## 报告与发布材料

| 文件 | 内容 |
|---|---|
| [v4.5 技术研究报告（英文 PDF）](HS-MoE_v4.5_Technical_Report_EN.pdf) · [英文 Markdown](report/v4.5/technical-report.en.md) | 主报告，共 16 页。第 12–13 页为预算、统计与数据契约，第 14–15 页为原始文献，第 16 页为验收条件。 |
| [v4.5 中文报告 PDF](HS-MoE_v4.5_技术研究报告.pdf) | 中文原稿依次为 [front](report/v4.5/front.md)、[hypotheses](report/v4.5/hypotheses.md)、[systems](report/v4.5/systems.md)、[protocol](report/v4.5/protocol.md)、[literature](report/v4.5/literature.md)、[close](report/v4.5/close.md)。 |
| [报告索引与勘补](report/v4.5/index.md) | H1c 槽位口径、首轮预算及对应的报告章节。 |
| [英文研究增补](report/v4.5/supplement/research.en.md) · [中文](report/v4.5/supplement/research.zh.md) · [证据复核](report/v4.5/supplement/evidence.md) | 独立检验中央构造器和方法演化，涵盖六领域、四周纵向观察和五组等工具预算的配对回放。实验待执行。 |
| [版本变更记录](CHANGELOG.md) · [Release notes](RELEASE_NOTES.md) | v4.5.1 发布包及历史版本的变更。 |
| [S0 起步清单](docs/S0_checklist.md) · [English](docs/S0_checklist.en.md) | 从 CPU 预检开始，再决定是否进入 GPU 先导。 |
| [v4.5 数据契约](schema/data_contract_v45.json) · [合成示例](schema/example_record_v45.json) | 依据报告第 13 页记录运行、数据与评估、执行与成本、变更与恢复。 |
| [v4.4 技术研究报告](HS-MoE_v4.4_技术研究报告.pdf) · [原始源稿](v44_report.md) | v4.4 历史材料。 |
| [v4.4 数据契约](schema/data_contract_mvp.json) · [历史示例](schema/example_record.json) | v4.4 记录继续使用旧契约校验。旧示例的 revision、哈希、指标和 CPU 折算均为演示值。v4.5 按实际设备占用记账。 |
| [引用信息](CITATION.cff) · [v4.5.1 BibTeX](HS-MoE-v4.5.1.bib) · [发布指南](docs/publishing_guide.md) · [English](docs/publishing_guide.en.md) | 唯一署名为 LILINPING。主报告引用 v4.5，增补引用 v4.5.1 的[版本 DOI](https://doi.org/10.5281/zenodo.24991529)。 |

## 验证设计

- **Track A 系统层。** H4 在受控知识事件流上比较普通 RAG、单时点过滤和双时点 TKE。按事件簇配对回放，记录时间一致正确率、每千请求训练误触发与真实能力缺口召回。
- **Track B 神经计算层。** Qwen3-0.6B-Base 用于冒烟，Qwen3-1.7B-Base 用于算法粗筛。H1c 比较同容量、同激活数的分层与平坦路由。H3 在等预算下比较固定配比、损失采样与持续能力误差反馈。
- **原生 MoE 推理。** 在同一固定快照上分别验收推理容量和权重缓存，记录峰值 HBM、实际权重搬运字节与服务指标。H8 先用 CPU 做四格消融。H6a/b 和 H7 先做 CPU 与轨迹筛选。演化锚点和物理锚点分别判定。

## 首轮预算

| 阶段 | 上限 |
|---|---:|
| S0 CPU 预检 | 0 GPU·h |
| S0 先导与资格 | 6 GPU·h |
| S1 / H1c 结构 | 14 GPU·h |
| S2 / H3 闭环 | 8 GPU·h |
| S3 / H4 影子回放 | 3 GPU·h |
| S4 / 原生 MoE | 10 GPU·h |
| 恢复、重跑与终测 | 7 GPU·h |
| **合计** | **48 GPU·h** |

进入各阶段前锁定配对种子或适用的重复单元、最小运行规模和停止线。首轮保留失败、缺失和右删失记录。H5 首轮 GPU 份额为零，H2、H9、H5 和确认性试验另立预算。

## 反馈实验结果

使用[中文复验模板](.github/ISSUE_TEMPLATE/criteria_regression.md)或[英文复验模板](.github/ISSUE_TEMPLATE/criteria_regression.en.md)，注明报告版本、阶段、假设、实验臂、重复单元和结果依据。提交门槛异议时请附证据与建议值。

## 文献

v4.5 对外部证据的适用条件及所采用版本见报告第 14–15 页。下表保留 v4.4 README 的历史引用和原用途表述。BAR 和 EMO 的初版分别发布于 2026 年 4 月和 5 月。v4.5 报告分别说明 BAR 的选择性解冻、Bevy 的特定并发条件，以及时序检索实证和项目设计的范围。

| 文献 | ID | 用途 |
|---|---|---|
| BAR：Train Separately, Merge Together | arXiv:2604.18473 | 证伪"后训练完全冻结共享层" |
| MaskCoFT | arXiv:2609.34077 | 掩码协同微调替代硬裁剪 |
| Bevy | arXiv:2611.04794 | 高并发有缓存场景预测预取有害→并发交错 |
| Stale-Document Poisoning | arXiv:2609.31342 | 过时文档可翻转正确答案→TKE 显式失效横幅 |
| EMO | arXiv:2605.06663 | 文档级共享池诱导模块化 |
| 其余 R/M/S/E/C 系列引用清单 | 请见 v4.3 完整版 | 保留 |

## 许可

内容以 [Creative Commons Attribution-ShareAlike 4.0（CC BY-SA 4.0）](LICENSE) 授权。
