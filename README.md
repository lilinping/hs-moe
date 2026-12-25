# HS-MoE v4.5 · Hierarchical Streaming Mixture-of-Experts

[简体中文](README.zh-CN.md)

[![Zenodo v4.5.1 DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24991529.svg)](https://doi.org/10.5281/zenodo.24991529)

LILINPING · Dual-Track Validation and Staged Experimental Protocol

Package release v4.5.1 adds a bilingual research supplement, report index, and evidence review. The primary report retains its v4.5 citation. [v4.5.1 release](https://github.com/lilinping/hs-moe/releases/tag/v4.5.1)

The project has yet to run GPU training or inference. Numbers in the report are parameter estimates, proposed preregistration thresholds, or attributed results from external studies. The 48 GPU·h cap covers first-round engineering triage. Confirmatory experiments use a new sealed evaluation set, power analysis, and a separate budget.

## How to evaluate a claim

Choose one hypothesis from the [English report](report/v4.5/technical-report.en.md). Write down its control and the result that would refute it. Follow the [S0 checklist](docs/S0_checklist.en.md) before running a comparison. Keep predicted thresholds, estimates and observed measurements separate.

For the research supplement, cite the [v4.5.1 DOI](https://doi.org/10.5281/zenodo.24991529) or use [BibTeX](HS-MoE-v4.5.1.bib). For the original protocol or data contract, use the v4.5 report identified in [CITATION.cff](CITATION.cff).

## Report and release materials

| File | Contents |
|---|---|
| [v4.5 technical report (English PDF)](HS-MoE_v4.5_Technical_Report_EN.pdf) · [English Markdown](report/v4.5/technical-report.en.md) | Primary edition, 16 pages. Pages 12–13 cover budget, statistics, and the data contract. Pages 14–15 cover primary literature. Page 16 lists acceptance criteria. |
| [v4.5 Chinese report PDF](HS-MoE_v4.5_技术研究报告.pdf) | Original Chinese sources are [front](report/v4.5/front.md), [hypotheses](report/v4.5/hypotheses.md), [systems](report/v4.5/systems.md), [protocol](report/v4.5/protocol.md), [literature](report/v4.5/literature.md), and [close](report/v4.5/close.md). |
| [Report index and clarifications](report/v4.5/index.md) | H1c slot counts, the first-round budget, and links to the corresponding report sections. |
| [English research supplement](report/v4.5/supplement/research.en.md) · [中文](report/v4.5/supplement/research.zh.md) · [Evidence review](report/v4.5/supplement/evidence.md) | Protocol for independent tests of the central task constructor and method evolution across six domains, using a four-week longitudinal study and five budget-matched arms in paired replay. The experiments are pending. |
| [Changelog](CHANGELOG.md) · [Release notes](RELEASE_NOTES.md) | Changes in package release v4.5.1 and previous releases. |
| [S0 checklist](docs/S0_checklist.en.md) · [中文](docs/S0_checklist.md) | Start with CPU preflight before deciding whether to run the GPU pilot. |
| [v4.5 data contract](schema/data_contract_v45.json) · [Synthetic example](schema/example_record_v45.json) | Records runs, data and evaluation, execution and cost, and change and recovery as described on page 13. |
| [v4.4 research report](HS-MoE_v4.4_技术研究报告.pdf) · [Original source](v44_report.md) | v4.4 archive. |
| [v4.4 data contract](schema/data_contract_mvp.json) · [Legacy example](schema/example_record.json) | Validate v4.4 records with the legacy contract. The old revisions, hashes, metrics, and CPU conversion are illustrative. v4.5 accounts for actual device usage. |
| [Citation metadata](CITATION.cff) · [v4.5.1 BibTeX](HS-MoE-v4.5.1.bib) · [Publishing guide](docs/publishing_guide.en.md) · [中文](docs/publishing_guide.md) | LILINPING is the sole author. Cite v4.5 for the original report and use the [v4.5.1 version DOI](https://doi.org/10.5281/zenodo.24991529) for the supplement. |

## Validation design

- **Track A, system layer.** H4 compares vanilla RAG, single-time filtering, and dual-time Temporal Knowledge Engine (TKE) on a controlled knowledge event stream. Replay paired event clusters and measure time-consistent correctness, false training triggers per thousand requests, and recall on real capability gaps.
- **Track B, neural computation.** Use Qwen3-0.6B-Base for smoke tests and Qwen3-1.7B-Base for triage. H1c compares hierarchical and flat routing at equal capacity and activation count. H3 compares fixed allocation, loss-based sampling, and sustained capability-error feedback under equal budgets.
- **Native MoE inference.** Evaluate capacity and weight caching separately on the same pinned checkpoint, recording peak HBM, actual bytes transferred for weights, and service metrics. Start H8 with a CPU factorial ablation and H6a/b and H7 with CPU or trace-based screening. Evaluate the evolution and physics anchors independently.

## First-round budget

| Stage | Cap |
|---|---:|
| S0 CPU preflight | 0 GPU·h |
| S0 pilot and qualification | 6 GPU·h |
| S1 / H1c routing structure | 14 GPU·h |
| S2 / H3 feedback | 8 GPU·h |
| S3 / H4 shadow replay | 3 GPU·h |
| S4 / native MoE | 10 GPU·h |
| Recovery, reruns, and final evaluation | 7 GPU·h |
| **Total** | **48 GPU·h** |

Pin paired seeds or the applicable replication units, minimum run scope, and stopping rules before each stage. Retain failures, missing runs, and right-censored costs. H5 receives zero GPU hours in the first round. H2, H9, H5, and confirmatory experiments require separate budgets.

## Reporting results

Use the [English recheck template](.github/ISSUE_TEMPLATE/criteria_regression.en.md) or the [Chinese recheck template](.github/ISSUE_TEMPLATE/criteria_regression.md). Record the report version, stage, hypothesis, arm, replication unit, and evidence. For a proposed threshold change, include evidence and a replacement value.

## References

Pages 14–15 of the v4.5 report document the versions used and what each study supports. The table below preserves the v4.4 README's reference entries and original descriptions. BAR and EMO first appeared in April and May 2026, respectively. The v4.5 report specifies the conditions for BAR's selective unfreezing and Bevy's concurrency results, and distinguishes the temporal retrieval evidence from the proposed HS-MoE design.

| Reference | ID | Role |
|---|---|---|
| BAR — Train Separately, Merge Together | [arXiv:2604.18473](https://arxiv.org/abs/2604.18473) | Refutes "post-training freeze-all-shared-layers" |
| MaskCoFT | [arXiv:2609.34077](https://arxiv.org/abs/2609.34077) | Masked co-finetuning as alternative to hard cropping |
| Bevy | [arXiv:2611.04794](https://arxiv.org/abs/2611.04794) | Predictive prefetch can hurt under high concurrency with cache → interleaved concurrency preferred |
| Stale-Document Poisoning | [arXiv:2609.31342](https://arxiv.org/abs/2609.31342) | Outdated docs can flip correct model answers → needs explicit invalidation banners |
| EMO | [arXiv:2605.06663](https://arxiv.org/abs/2605.06663) | Document-level shared pool induces emergent modularity |
| The full R/M/S/E/C reference list | See the v4.3 complete report | All other citations retained |

## License

Content is licensed under [Creative Commons Attribution-ShareAlike 4.0 (CC BY-SA 4.0)](LICENSE).
