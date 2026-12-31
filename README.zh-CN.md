# HS-MoE v4.5 · 分层流式混合专家模型

**HS-MoE 是一种语言模型架构设想，目标是在保证回答质量的同时减少计算。** 不同请求会用到相同的通用能力，也各有需要的专门能力。模型保留共享主干处理通用部分，再根据输入只启用少量相关的专家模块。

仓库帮助做检索、训练和推理评估的人判断三件事。

- **拿什么比。** 用报告选择基线，提前统一质量要求和预算口径，再对照检索、专家选择或推理方案。
- **什么时候可以上 GPU。** 用 CPU 预检清单核对软件和数据版本、检查运行输入，并用轨迹核查缓存行为。
- **哪些结果需要复核。** 用[离线校验器](schema/check_records.py)找出 v4.4 和 v4.5 记录中缺失或不符合契约的字段，再按规约判断是资料过时、工具出错，还是模型反复做错。

在 CPU 演示中，同一份合成记录按原标签可以通过，改标成正式运行后会被拒绝。设想中的模型能否保持回答质量、节省多少计算，仍待 GPU 实验测量。

[English](README.md) · [中文技术报告 PDF](HS-MoE_v4.5_技术研究报告.pdf) · [报告索引](report/v4.5/index.md) · [英文研究索引](README.en.md) · [用 CPU 做预检](docs/S0_checklist.md)

[Zenodo 报告与增补存档](https://doi.org/10.5281/zenodo.24991529) · [v4.5.1 发布包](https://github.com/lilinping/hs-moe/releases/tag/v4.5.1)

## 从一个研究问题开始

1. 从[技术报告](report/v4.5/technical-report.en.md)选一个假设，写清楚拿什么做对照、一次独立重复按什么计算，以及出现什么结果就应推翻假设。
2. 按 [S0 清单](docs/S0_checklist.md)提前固定数据、模型与代码版本、权限、配对种子或其他重复单元、最小执行范围和停止规则。
3. 记录结果、失败和未启动的运行。因预算提前停止时，记录截至停止时的实际开销，并把总成本标为未完整观测。用[复核模板](.github/ISSUE_TEMPLATE/criteria_regression.md)提交别人可以复现的分歧。

## 验证设计

假设周三发布的更正说明一条规则从周一生效。H4 先查权限，再分别检查规则何时适用、更正何时可见。证据截止在周一时，周三的更正必须排除。把截止时间推迟后，同一个关于周一的问题才可能用上它。越权或使用截止时间之后的证据都直接判失败。

H4 还会对照复查已有成果、重新检索证据和使用确定性工具的效果。只有证据已核实、工具正常，而且错误在独立样例上仍可复现，才考虑将其列为训练候选。

在模型内部，共享主干保持运行，路由器为每个词元挑选要启用的专家。

| 研究问题 | 对照方式 | 要保留的证据 |
| --- | --- | --- |
| Track A · H4 时间知识 | 用同一批事件簇对照普通检索增强生成（RAG）、单时点过滤和检查两个时点的时间知识引擎 | 答案与所问时点是否一致、每千请求误触发训练的次数、能发现多少真实能力缺口 |
| Track B · [H1c 路由](report/v4.5/technical-report.en.md#h1c-primary-comparison-at-equal-capacity) | 在四个注入层分别做对照。分层路由选一个部门槽和该部门三个岗位中的一个，平坦路由从同样八个等宽槽中选两个 | 两组容量相等，每层都激活两个槽。[索引](report/v4.5/index.md)说明两个共享槽和六个岗位槽 |
| Track B · H3 反馈 | 在相同预算下，比较固定配比、按训练损失采样和按持续出现的能力测试错误分配预算 | 配对评估记录，包括生成和评分成本 |
| 原生 MoE 推理 | 用同一模型检查点分别测试能驻留多少权重、缓存权重能带来什么效果 | GPU 显存（HBM）峰值、实际搬运的权重字节数和服务指标 |

规约用 Qwen3-0.6B-Base 做冒烟测试，用 Qwen3-1.7B-Base 做初筛。H8 先在 CPU 上逐项切换缓存和调度因素做对照，H6a/b 和 H7 先做 CPU 或轨迹筛选。路由和学习的试验与原生推理试验分别验收。后续比较全流程成本时，要同时核对质量，并计入训练、推理、重跑和失败开销。

v4.5.1 增补另设任务规划和方法复用研究。[Constructor Lab](https://github.com/lilinping/constructor-lab)提供了同一项目内比较做法的例子，它在 [Codex Latency Doctor](https://github.com/lilinping/codex-latency-doctor) 中对照了重发完整任务说明和只发本次变更。Lab 记录通过验收的交付、失败和重试。HS-MoE 的工作流研究仍需独立测量。

## 不用 GPU，先读懂一份记录

从仓库根目录用 Python 3，可以按 [v4.5 契约](schema/data_contract_v45.json)快速查看 [H4 合成示例](schema/example_record_v45.json)。这一步只用 Python 标准库。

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

这两项检查确认顶层必填字段齐全，声明的协议版本相符。`NOT_RUN None` 表示实验未执行，主指标仍未知。完整校验使用 JSON Schema Draft 2020-12。

## 校验器能查出什么

离线[校验程序](schema/check_records.py)可以按所选的 v4.4 或 v4.5 数据契约检查仓库示例或自己的 JSON 记录。v4.5 契约能查出无效时间，也能发现已标为 `PASS` 却缺少数值主指标的记录。资料是否可信、授权是否有效、指标是否真实，仍需审阅者核实。[仓内快照](RELEASE_NOTES.md#record-checks-2026-12-31)介绍了这些检查。

可先看 [v4.5 的合成样例](schema/example_record_v45.json)，再[用 CPU 复现检查](#离线演示输出)。

我们用同一份 [H4 合成记录](schema/example_record_v45.json)和 v4.5 契约，离线对照[旧版快速示例](https://github.com/lilinping/hs-moe/blob/de3996ba8599a8a81011b1ecb3f4ebde6cd9ffe1/README.md#read-a-run-record-without-a-gpu)和[当前校验器](schema/check_records.py)。第二行只把 `record_kind` 从 `synthetic_fixture` 改成 `run`。

| 输入 | 旧版快速示例 | 当前校验器 |
| --- | --- | --- |
| 原始 [H4 合成样例](schema/example_record_v45.json) | 打印 `NOT_RUN None`，退出码为 0 | 按合成记录通过校验，退出码为 0 |
| 同一份记录改标为正式运行 | 仍打印 `NOT_RUN None`，退出码为 0 | 拒绝该记录，退出码为 1。缺少代码版本、数据快照、数据摘要、许可和授权 |

用规约中的拟定阈值设计实验。汇报时分别写清自己的测量、估算和外部论文结果。上面的对照只展示同一份样例在两种检查下分别会发生什么。[查看离线演示输出](#离线演示输出)。

### 离线演示输出

在 macOS 或 Linux 上，从仓库根目录用 Python 3.11 或更高版本运行。装好依赖后可以离线运行。Windows 用户把 `.venv/bin/python` 换成 `.venv\Scripts\python.exe`。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install 'jsonschema[format-nongpl]>=4.18,<5'
.venv/bin/python schema/check_records.py
```

`.venv/bin/python schema/check_records.py` 会先为原样例打印 `NOT_RUN None`，再修改内存里的副本并输出以下信息。磁盘上的样例文件保持原样。

```text
Relabeled run rejected on 5 fields
data.authorization
data.data_hash
data.license
data.snapshot
protocol.fixed_revisions.code
```

用 `.venv/bin/python schema/check_records.py my_record.json` 检查自己的 v4.5 记录。旧版 v4.4 记录加 `--legacy`。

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
