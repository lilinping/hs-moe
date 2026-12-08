# HS-MoE v4.5 release notes

HS-MoE v4.5 is LILINPING's research report and staged experimental protocol for validating a hierarchical streaming mixture-of-experts design. The project has yet to run GPU training or inference. The first-round budget covers engineering triage. Confirmatory runs use a new sealed evaluation set, power analysis, and a separate budget.

## Changes since v4.4

- **System track.** H4 compares vanilla RAG, single-time filtering, and dual-time TKE on paired event clusters. It records time-consistent correctness, false training triggers per thousand requests, and recall on real capability gaps.
- **Neural-computation track.** The pilot uses Qwen3-0.6B-Base for smoke tests. Qwen3-1.7B-Base supports H1c's matched comparison of hierarchical and flat routing and H3's equal-budget comparison of fixed allocation, loss-based sampling, and capability-error feedback.
- **Native MoE inference.** The first round evaluates capacity and weight caching separately on the same pinned checkpoint, with actual transfer bytes and service metrics. H8 starts with CPU trace ablations. H6a/b and H7 start with CPU or trace-based screening.
- **First-round budget.** S0 starts with zero-GPU CPU preflight. S0 qualification, S1/H1c, S2/H3, S3/H4, S4/native MoE, and recovery/reruns/final evaluation have caps of 6, 14, 8, 3, 10, and 7 GPU·h, respectively. H5 receives no first-round GPU allocation. H2, H9, H5, and confirmatory experiments use separate budgets.
- **Run records.** The v4.5 contract covers run identity, data and evaluation, execution and costs, and change and recovery records. v4.4 records continue to have their own validation path.

## Files

- [v4.5 technical report (English PDF, 16 pages)](HS-MoE_v4.5_Technical_Report_EN.pdf) and [English Markdown](report/v4.5/technical-report.en.md)
- [v4.5 original Chinese PDF](HS-MoE_v4.5_技术研究报告.pdf) and [Chinese Markdown sources](report/v4.5/)
- [Changelog](CHANGELOG.md), [v4.5 schema](schema/data_contract_v45.json), and [synthetic example](schema/example_record_v45.json)
- [Chinese S0 checklist](docs/S0_checklist.md) and [English S0 checklist](docs/S0_checklist.en.md)
- [Chinese recheck template](.github/ISSUE_TEMPLATE/criteria_regression.md) and [English recheck template](.github/ISSUE_TEMPLATE/criteria_regression.en.md)
- [Archived v4.4 PDF](HS-MoE_v4.4_技术研究报告.pdf) and [original v4.4 source](v44_report.md)

See pages 14–15 of the report for the findings and conditions of the cited studies. The [citation metadata](CITATION.cff) identifies the author and version. A DOI is pending release archiving.

Licensed under [CC BY-SA 4.0](LICENSE).
