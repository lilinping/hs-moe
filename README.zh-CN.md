# HS-MoE v4.5 · 分层流式混合专家模型

**HS-MoE 研究怎样在保持回答质量的同时，降低 AI 的计算成本。** 仓库里有技术报告、对照实验方案和检查实验记录的工具。

[English](README.md) · [中文技术报告 PDF](HS-MoE_v4.5_技术研究报告.pdf) · [报告索引](report/v4.5/index.md) · [英文研究索引](README.en.md) · [用 CPU 做预检](docs/S0_checklist.md)

| 研究问题 | 怎么验证 |
| --- | --- |
| 能不能复用已有成果，又不把过时的答案拿来用 | 用同一批问题比较不同检索方法，专门加入事后更正和当时还不知道的信息。 |
| 模型能不能更快地选对专家 | 在容量相同的前提下，比较直接从全部专家中选，和先选小组再选组内专家。 |
| 少花了算力，质量有没有跟着下降 | 在相同预算下比较回答质量和计算成本，把失败、重跑和推理的开销一并记下。 |

**研究进度**　当前交付的是实验方案和记录校验工具。GPU 训练和推理实验仍待开展，实际降本幅度尚未测出。

[Zenodo 报告与增补存档](https://doi.org/10.5281/zenodo.24991529) · [v4.5.1 发布包](https://github.com/lilinping/hs-moe/releases/tag/v4.5.1)

**以实验记录校验为例。** [H4 样例](schema/example_record_v45.json)作为合成记录可以通过校验。只把它的标签改成正式运行，程序就会指出**缺少 5 项信息**。这一步只能检查记录的结构。项目还没有做 GPU 训练或推理实验，节省多少成本、质量能否保持都需要实测。

在 macOS 或 Linux 上，从仓库根目录用 Python 3.11 或更高版本运行。装好依赖后，[校验程序](schema/check_records.py)可以离线使用。Windows 用户把 `.venv/bin/python` 换成 `.venv\Scripts\python.exe`。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install 'jsonschema[format-nongpl]>=4.18,<5'
.venv/bin/python schema/check_records.py
```

程序会输出 `NOT_RUN None` 和 `Relabeled run rejected on 5 fields`。正式运行需要代码版本、数据快照、数据摘要、许可和授权。演示只改内存副本。用 `.venv/bin/python schema/check_records.py my_record.json` 可以检查自己的 v4.5 记录。旧版 v4.4 记录加 `--legacy`。

**研究进度。** [仓内快照](RELEASE_NOTES.md#record-checks-2026-12-31)为 v4.5 规约和 v4.5.1 增补提供记录校验。拟定阈值可用来设计实验，估算和外部研究结果需与自己的测量值分开记录。

## 不用 GPU，先读懂一份记录

如果只想快速查看，无需安装依赖。在仓库根目录用 Python 3 对照 [v4.5 契约](schema/data_contract_v45.json)，检查 [H4 合成示例](schema/example_record_v45.json)。

```sh
python3 -IBS - <<'PY'
import json
from pathlib import Path

schema = json.loads(Path("schema/data_contract_v45.json").read_text(encoding="utf-8"))
record = json.loads(Path("schema/example_record_v45.json").read_text(encoding="utf-8"))
assert set(schema["required"]) <= record.keys()
assert record["protocol"]["version"] == schema["properties"]["protocol"]["properties"]["version"]["const"]
path = record["path"]
print(record["record_kind"], record["protocol"]["version"], path["hypothesis"])
print(path["outcome"]["stop_reason"], path["outcome"]["primary_metric_value"])
PY
```

```text
synthetic_fixture v4.5 H4
NOT_RUN None
```

样例包含必需的顶层字段，声明的协议版本也相符。`NOT_RUN` 表明实验没有执行，主指标缺失，应保留为未知。上面只核两项结构条件。完整校验需要支持 JSON Schema Draft 2020-12 的验证器。

## 从一个研究问题开始

1. 在[技术报告](report/v4.5/technical-report.en.md)中选一项假设，写明对照、重复单元和足以推翻它的结果。
2. 按 [S0 清单](docs/S0_checklist.md) 固定数据、模型与代码版本、权限、配对种子或其他重复单元、最小执行范围和停止规则。
3. 记录结果、失败、缺跑和右删失成本。可复现的分歧用[复核模板](.github/ISSUE_TEMPLATE/criteria_regression.md)说明。

假设周三才收到一份追溯到周一的更正。如果只允许看周一已有的证据，系统能答对周一的问题吗？H4 先过滤权限，再检查事实的适用时点和证据的可见截止时点。截止周一时，系统必须排除周三的更正。如果截止日期推迟，回答同一个周一的问题就可能用上这份更正。越权或泄漏未来信息都直接判失败。

## 验证设计

| 研究问题 | 对照方式 | 要保留的证据 |
| --- | --- | --- |
| Track A · H4 时间知识 | 对同一批事件簇，分别使用普通 RAG、单时点过滤和双时点时间知识引擎 | 时间一致正确率、每千请求训练误触发次数、真实能力缺口召回 |
| Track B · [H1c 路由](report/v4.5/technical-report.en.md#h1c-primary-comparison-at-equal-capacity) | 四个注入层分别对照。分层路由选一个部门槽和该部门三个岗位中的一个，平坦路由从同样八个等宽槽中选两个 | 容量与激活数相同。[索引](report/v4.5/index.md)说明两个共享槽和六个岗位槽的口径 |
| Track B · H3 反馈 | 等预算比较固定配比、损失采样和持续能力误差反馈 | 配对评估记录，包括生成和评分成本 |
| 原生 MoE 推理 | 在同一检查点分别验证推理容量和权重缓存 | HBM 峰值、权重实际搬运字节数和服务指标 |

规约指定用 Qwen3-0.6B-Base 做冒烟测试，用 Qwen3-1.7B-Base 做初筛。H8 先做 CPU 消融，H6a/b 和 H7 先做 CPU 或轨迹筛选。演化锚点和物理锚点独立判定。

## 校验器能查出什么

我们用同一份 [H4 合成记录](schema/example_record_v45.json)和 v4.5 数据契约，离线运行了[旧版快速示例](https://github.com/lilinping/hs-moe/blob/de3996ba8599a8a81011b1ecb3f4ebde6cd9ffe1/README.md#read-a-run-record-without-a-gpu)和[当前校验器](schema/check_records.py)。第二行只把 `record_kind` 从 `synthetic_fixture` 改成 `run`。

| 输入 | 旧版快速示例 | 当前校验器 |
| --- | --- | --- |
| 原始合成记录 | 打印 `NOT_RUN None` 并正常退出 | 按合成记录通过校验 |
| 同一份记录改标为正式运行 | 仍打印 `NOT_RUN None` 并正常退出 | 拒绝该记录，指出缺少代码版本、数据快照、数据摘要、许可和授权 |

快速示例检查必填的顶层字段和协议版本。当前校验器还会检查正式运行所需的字段。模型的回答质量和算力成本仍待实验验证。[查看离线演示输出](#离线演示输出)。

### 离线演示输出

按上方步骤安装后，运行 `.venv/bin/python schema/check_records.py`。内置演示在内存中改标，并打印以下信息。

```text
Relabeled run rejected on 5 fields
data.authorization
data.data_hash
data.license
data.snapshot
protocol.fixed_revisions.code
```

## 首轮预算

| 阶段 | GPU 小时上限 |
| --- | ---: |
| S0 CPU 预检 | 0 |
| S0 先导与资格 | 6 |
| S1 · H1c 路由 | 14 |
| S2 · H3 反馈 | 8 |
| S3 · H4 影子回放 | 3 |
| S4 · 原生 MoE | 10 |
| 恢复、重跑和最终评估 | 7 |
| **合计** | **48** |

48 GPU 小时是首轮工程筛查上限。H5 首轮获得零 GPU 小时。H2、H9、H5 和确认性实验需要另列预算。确认性实验还需要功效分析和新的封存评估集。

## 报告与发布材料

| 材料 | 用途 |
| --- | --- |
| [英文主报告 PDF](HS-MoE_v4.5_Technical_Report_EN.pdf) · [英文 Markdown](report/v4.5/technical-report.en.md) · [中文 PDF](HS-MoE_v4.5_技术研究报告.pdf) | 第 12 至 13 页为预算、统计和数据契约，第 14 至 15 页为文献，第 16 页为验收条件 |
| [报告索引与勘补](report/v4.5/index.md) | 阅读中文各章原稿，核对 H1c 槽位和预算范围 |
| [概览](report/v4.5/front.md) · [假设](report/v4.5/hypotheses.md) · [参数账本](report/v4.5/systems.md) · [实验协议](report/v4.5/protocol.md) · [交付标准](report/v4.5/close.md) | 直接查阅各章中文原稿 |
| [中文增补](report/v4.5/supplement/research.zh.md) · [English](report/v4.5/supplement/research.en.md) · [证据复核](report/v4.5/supplement/evidence.md) | 拟在六个领域独立检验任务构造与方法演化，包含四周纵向观察和五组等预算配对回放。实验待执行，成本单独记录 |
| [变更记录](CHANGELOG.md) · [发布说明](RELEASE_NOTES.md) · [发布指南](docs/publishing_guide.md) · [English](docs/publishing_guide.en.md) | 核对版本变化和引用规则 |
| [v4.4 PDF](HS-MoE_v4.4_技术研究报告.pdf) · [源稿](v44_report.md) · [旧契约](schema/data_contract_mvp.json) · [旧示例](schema/example_record.json) | v4.4 记录沿用旧契约。旧版 CPU 折算只作示例，v4.5 记录实际设备占用 |

## 反馈实验结果

使用[中文模板](.github/ISSUE_TEMPLATE/criteria_regression.md)或[英文模板](.github/ISSUE_TEMPLATE/criteria_regression.en.md)，写明版本、阶段、假设、实验组、重复单元和支持记录。建议修改阈值时，请同时给出新值和依据。

## 文献

唯一署名为 LILINPING。引用 v4.5 规约或数据契约时，采用 [CITATION.cff](CITATION.cff) 的首选报告条目。引用增补时使用 [v4.5.1 版本 DOI](https://doi.org/10.5281/zenodo.24991529) 或 [BibTeX](HS-MoE-v4.5.1.bib)。

[文献说明](report/v4.5/literature.md)列出外部结果适用的条件和证据范围。早期阅读清单包括 [BAR](https://arxiv.org/abs/2604.18473) · [MaskCoFT](https://arxiv.org/abs/2609.34077) · [Bevy](https://arxiv.org/abs/2611.04794) · [Stale-Document Poisoning](https://arxiv.org/abs/2609.31342) · [EMO](https://arxiv.org/abs/2605.06663)。

## 许可

[知识共享署名与相同方式共享 4.0](LICENSE)（CC BY-SA 4.0）。
