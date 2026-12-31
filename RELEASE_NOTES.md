# HS-MoE release notes

## Record checks 2026-12-31

Repository tag `checks-2026-12-31` adds an offline [record checker](schema/check_records.py) and [bilingual instructions](README.md). The checker validates the v4.4 and v4.5 examples against their respective Draft 2020-12 schemas. Relabeling the H4 fixture as a run flags five missing values. An invalid time or a passing result with no primary metric also fails validation.

This snapshot covers data entry and validation. The v4.5 report, v4.5.1 research supplement, original schemas and DOI remain unchanged. Cite the version of the research you used and link the exact checker revision separately. No GPU experiment was conducted.

[中文使用说明](README.zh-CN.md) · 本次是仓内校验工具快照，保留原报告与引用。样例通过只代表数据结构符合规约。

## HS-MoE v4.5.1 release notes

HS-MoE v4.5.1 adds a bilingual research supplement and evidence review to LILINPING's v4.5 research report and staged experimental protocol for validating a hierarchical streaming mixture-of-experts design. The project has yet to run GPU training or inference. The first-round budget covers engineering triage. Confirmatory runs use a new sealed evaluation set, power analysis, and a separate budget.

## Added in v4.5.1

- The [report index and clarifications](report/v4.5/index.md) map the English and Chinese editions to the H1c eight-slot design and the original first-round budget.
- The [English research supplement](report/v4.5/supplement/research.en.md) and [Chinese edition](report/v4.5/supplement/research.zh.md) propose independent tests of the central task constructor and method evolution, with five budget-matched arms across six domains, a four-week personal study, and paired replay. They track human effort, all-in costs, and reliance on external capabilities. The experiments are pending.
- The [evidence review](report/v4.5/supplement/evidence.md) records primary sources, counterevidence, pinned implementations, and the verification of the five historical arXiv entries.

The original report retains its [v4.5 citation](https://github.com/lilinping/hs-moe/releases/tag/v4.5). Cite v4.5.1 when referring to the research supplement.

## Changes since v4.4

- **System track.** H4 compares vanilla RAG, single-time filtering, and dual-time TKE on paired event clusters. It records time-consistent correctness, false training triggers per thousand requests, and recall on real capability gaps.
- **Neural-computation track.** The pilot uses Qwen3-0.6B-Base for smoke tests. Qwen3-1.7B-Base supports H1c's matched comparison of hierarchical and flat routing and H3's equal-budget comparison of fixed allocation, loss-based sampling, and capability-error feedback.
- **Native MoE inference.** The first round evaluates capacity and weight caching separately on the same pinned checkpoint, with actual transfer bytes and service metrics. H8 starts with CPU trace ablations. H6a/b and H7 start with CPU or trace-based screening.
- **First-round budget.** S0 starts with zero-GPU CPU preflight. S0 qualification, S1/H1c, S2/H3, S3/H4, S4/native MoE, and recovery/reruns/final evaluation have caps of 6, 14, 8, 3, 10, and 7 GPU·h, respectively. H5 receives no first-round GPU allocation. H2, H9, H5, and confirmatory experiments use separate budgets.
- **Run records.** The v4.5 contract covers run identity, data and evaluation, execution and costs, and change and recovery records. v4.4 records continue to have their own validation path.

## Files

- [v4.5 technical report (English PDF, 16 pages)](HS-MoE_v4.5_Technical_Report_EN.pdf) and [English Markdown](report/v4.5/technical-report.en.md)
- [v4.5 original Chinese PDF](HS-MoE_v4.5_技术研究报告.pdf) and [Chinese source index](report/v4.5/index.md)
- [Changelog](CHANGELOG.md), [v4.5 schema](schema/data_contract_v45.json), and [synthetic example](schema/example_record_v45.json)
- [Chinese S0 checklist](docs/S0_checklist.md) and [English S0 checklist](docs/S0_checklist.en.md)
- [Chinese recheck template](.github/ISSUE_TEMPLATE/criteria_regression.md) and [English recheck template](.github/ISSUE_TEMPLATE/criteria_regression.en.md)
- [Archived v4.4 PDF](HS-MoE_v4.4_技术研究报告.pdf) and [original v4.4 source](v44_report.md)

See pages 14–15 of the report for the findings and conditions of the cited studies. The [citation metadata](CITATION.cff) identifies the release and the original report. For the research supplement, use the [v4.5.1 BibTeX](HS-MoE-v4.5.1.bib) and the [Zenodo version DOI](https://doi.org/10.5281/zenodo.24991529).

Licensed under [CC BY-SA 4.0](LICENSE).
