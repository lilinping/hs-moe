# HS-MoE v4.5 report index / 报告索引与勘补

| Edition / 版本 | Files / 文件 |
| --- | --- |
| **v4.5 English primary edition / 英文主报告** | [PDF](../../HS-MoE_v4.5_Technical_Report_EN.pdf) · [Markdown](technical-report.en.md) |
| **v4.5 original Chinese / 中文原报告** | [PDF](../../HS-MoE_v4.5_技术研究报告.pdf) · [总述](front.md) · [假设](hypotheses.md) · [系统](systems.md) · [规约](protocol.md) · [文献](literature.md) · [收尾](close.md) |
| **v4.4 archive / 历史档案** | [PDF](../../HS-MoE_v4.4_技术研究报告.pdf) · [Markdown](../../v44_report.md) |
| **v4.5.1 research supplement / 研究增补** | [English supplement](supplement/research.en.md) · [中文增补](supplement/research.zh.md) · [Evidence review / 证据复核](supplement/evidence.md) |

## Navigation

| Question / 问题 | Location / 位置 |
| --- | --- |
| H1c hierarchy and equal width / 分层结构与同宽对照 | [English §H1c](technical-report.en.md#h1c-primary-comparison-at-equal-capacity) · [中文假设](hypotheses.md) |
| Qualification and first-round budget / 放行与首轮预算 | English report p. 12 · [中文规约](protocol.md) · [English S0 checklist](../../docs/S0_checklist.en.md) · [中文清单](../../docs/S0_checklist.md) |
| Record layout and sharing / 运行记录和结果发布 | English report p. 13 · [v4.5 schema](../../schema/data_contract_v45.json) · [synthetic example](../../schema/example_record_v45.json) |
| External evidence / 外部证据 | English report pp. 14–15 · [中文文献](literature.md) · [fresh evidence review](supplement/evidence.md) |
| Task constructor and method evolution / 中央构造器与方法演化 | [English protocol](supplement/research.en.md) · [中文规约](supplement/research.zh.md) |

## Reading clarifications / 阅读勘补

1. **H1c slot count.** The budget table uses “2 × 3” for role groups. Each of the four injection layers has eight equal-width slots in the full protocol, consisting of two department-shared slots and six role slots. The hierarchical arm activates one department slot and one of its three role slots. The flat arm activates two of the same eight slots. Capacity, active slot count, and the registered comparisons follow the detailed H1c definition.

   **H1c 槽位。** 首轮预算表的「2 × 3」是岗位分组简写。完整规约规定四个注入层的每层有 2 个部门共享槽和 6 个岗位槽，共 8 个同宽槽。组织臂选一个部门槽和一个该部门岗位槽，平坦臂从同样的 8 槽选 2 个。以 H1c 详细定义核对容量、激活数量与对照。
2. **Budget scope.** S0 CPU preflight is 0 GPU·h. Qualification, S1, S2, S3, S4 and the common reserve have caps of 6, 14, 8, 3, 10 and 7 GPU·h. The 48 GPU·h screens engineering feasibility. H5 has no first-round GPU allocation. The personal workflow supplement logs CPU, authorized API and human costs in a separate ledger.

   **预算口径。** S0 CPU 预检为 0 GPU·h，GPU 资格、S1、S2、S3、S4 及共享储备上限依次为 6、14、8、3、10、7 GPU·h，共 48 GPU·h，供首轮工程筛查。H5 首轮不分配 GPU。增补的个人工作流独立记账 CPU、已授权 API 和人时。
3. **Evidence boundaries.** The original report comprises proposed thresholds, estimates, and cited results. Record measured outcomes separately from the protocol. Weight-level modularity and GPU claims require experiments from the original report.

   **证据边界。** 主报告包括待检验门槛、估算与引用结果。归档时区分规约与实测。增补的工作流、外部调用和基准证据分别记载，权重级模块性与 GPU 实验仍按主报告验收。
