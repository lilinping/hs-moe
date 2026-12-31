# HS-MoE v4.5 · Hierarchical Streaming Mixture-of-Experts

**HS-MoE proposes a way to spend less computing power on each answer while maintaining its quality.** Requests can share the same basic language abilities while needing different specialist skills. The design keeps the common part of the model active and switches on only the specialist modules needed for each piece of input.

For researchers working on retrieval, training or inference, the repository helps make three decisions.

- **What to compare.** Use the report to choose a baseline and set the same quality and budget rules before testing a change to retrieval, expert selection or inference.
- **When a run is ready for the GPU.** Use the CPU preflight checklist to verify software and data versions, check run inputs and review cache behavior from traces.
- **Which results need a closer look.** Use the [offline checker](schema/check_records.py) to find missing or invalid fields in v4.4 and v4.5 records. Use the protocol to distinguish stale evidence or a failed tool from an error the model keeps making.

In the CPU demo, a synthetic record passes under its original label. Changing the label to a real run makes the checker reject it. GPU tests are still needed to measure the proposed model's answer quality and computing costs.

[简体中文](README.zh-CN.md) · [Technical report (PDF)](HS-MoE_v4.5_Technical_Report_EN.pdf) · [Report index](report/v4.5/index.md) · [Research guide](README.en.md) · [CPU preflight](docs/S0_checklist.en.md)

[Archived report and supplement on Zenodo](https://doi.org/10.5281/zenodo.24991529) · [v4.5.1 release](https://github.com/lilinping/hs-moe/releases/tag/v4.5.1)

## How to evaluate a claim

1. Pick a hypothesis in the [technical report](report/v4.5/technical-report.en.md). Decide what to compare it with, what counts as one independent repeat, and what result would make you reject the idea.
2. Follow the [S0 checklist](docs/S0_checklist.en.md). Fix the data, model and code revisions, permissions, paired seeds or other units of replication, minimum run scope and stopping rules before running the comparison.
3. Log outcomes, failed attempts and runs that never started. If a budget limit stops a run, record its cost up to the stop and mark the total as incomplete. Use the [recheck template](.github/ISSUE_TEMPLATE/criteria_regression.en.md) to report a disagreement someone else can reproduce.

## Validation design

Suppose a correction published on Wednesday says a policy took effect on Monday. H4 checks permissions first, then separates the date the policy applies from the date the correction became available. A Monday evidence cutoff excludes the Wednesday correction. A later cutoff can make that correction eligible for the same Monday question. Using unauthorized evidence or evidence from after the cutoff fails the test.

H4 also tests what happens when the system revalidates a prior answer, retrieves fresh evidence, or calls a deterministic tool. Treat an error as a training candidate only after it persists on independent probes with verified evidence and a working tool.

In the model design, the shared path remains active and the router chooses which experts process each token.

| Research question | Comparison | Evidence to collect |
| --- | --- | --- |
| Track A · H4 temporal knowledge | Replay the same groups of events through ordinary retrieval-augmented generation (RAG), a filter using one time, and the Temporal Knowledge Engine using both times | Whether answers are correct for the requested time, false training triggers per thousand requests, and how many genuine capability gaps the system finds |
| Track B · [H1c routing](report/v4.5/technical-report.en.md#h1c-primary-comparison-at-equal-capacity) | At each of four injection layers, the hierarchical router chooses a department slot and one of its three role slots. The flat router chooses two from the same eight equal-width slots | Hold capacity and the two active slots fixed across both arms. The [index](report/v4.5/index.md) identifies the two shared and six role slots |
| Track B · H3 feedback | With the same budget, compare a fixed allocation, sampling by training loss, and allocation based on persistent errors on capability tests | Paired evaluation records, including generation and scoring costs |
| Native MoE inference | Use the same checkpoint to test how much of the model fits and how weight caching performs in separate comparisons | Peak GPU memory (HBM), actual bytes of weights transferred, and service metrics |

The protocol uses Qwen3-0.6B-Base for smoke tests and Qwen3-1.7B-Base for screening. H8 starts with CPU comparisons that switch individual caching and scheduling factors on and off. H6a/b and H7 start with CPU or trace screening. Assess the routing and learning tests separately from the native inference tests. For a later lifecycle comparison, judge quality alongside training, inference and rerun costs, with failed attempts included.

The v4.5.1 supplement proposes a separate study of task planning and reusable methods. [Constructor Lab](https://github.com/lilinping/constructor-lab) illustrates how to compare workflows within a project. In [Codex Latency Doctor](https://github.com/lilinping/codex-latency-doctor), it compared resending a full brief with sending only the update. Lab tracks accepted deliveries, failed attempts and retries. The HS-MoE workflow study still needs its own measurements.

## Read a run record without a GPU

With Python 3 at the repository root, you can inspect the [synthetic H4 example](schema/example_record_v45.json) using the [v4.5 contract](schema/data_contract_v45.json). This inspection uses only Python's standard library.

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

The two checks confirm that the top-level required fields are present and that the protocol version is correct. `NOT_RUN None` means the experiment did not run and the primary metric is unknown. Full validation uses JSON Schema Draft 2020-12.

## What the record checker catches

The offline [checker](schema/check_records.py) checks the bundled examples or a local JSON record against the selected v4.4 or v4.5 schema. The v4.5 contract can catch an invalid timestamp or a run marked `PASS` with no numeric primary metric. Reviewers still need to verify the data, the permissions and the reported measurement. The [repository snapshot](RELEASE_NOTES.md#record-checks-2026-12-31) documents these checks.

Try [the v4.5 sample](schema/example_record_v45.json) and [reproduce the check](#offline-demo-output).

We ran the [original quick example](https://github.com/lilinping/hs-moe/blob/de3996ba8599a8a81011b1ecb3f4ebde6cd9ffe1/README.md#read-a-run-record-without-a-gpu) and the [current checker](schema/check_records.py) offline with the same [synthetic H4 record](schema/example_record_v45.json) and v4.5 schema. In the second row, we changed only `record_kind` from `synthetic_fixture` to `run`.

| Input | Original quick example | Current checker |
| --- | --- | --- |
| Original synthetic [H4 example](schema/example_record_v45.json) | Prints `NOT_RUN None` and exits with code 0 | Accepts the record as synthetic (exit 0) |
| Same record labeled as a real run | Still prints `NOT_RUN None` and exits with code 0 | Rejects it (exit 1) because code revision, data snapshot, hash, license and authorization are missing |

Use the stated thresholds to plan an experiment. When reporting results, distinguish your measurements, estimates and the findings of other studies. The comparison above measures validation behavior on one fixture. [See the offline demo output](#offline-demo-output).

### Offline demo output

From the repository root on macOS or Linux, use Python 3.11 or later. After installing the dependency, the checker runs offline. On Windows, use `.venv\Scripts\python.exe` in place of `.venv/bin/python`.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install 'jsonschema[format-nongpl]>=4.18,<5'
.venv/bin/python schema/check_records.py
```

The `.venv/bin/python schema/check_records.py` command prints `NOT_RUN None` for the original sample, then changes the label in memory and prints these lines. The sample on disk stays intact.

```text
Relabeled run rejected on 5 fields
data.authorization
data.data_hash
data.license
data.snapshot
protocol.fixed_revisions.code
```

Use `.venv/bin/python schema/check_records.py my_record.json` to validate a local v4.5 record. Add `--legacy` for v4.4.

## First-round budget

| Stage | GPU-hour cap |
| --- | ---: |
| S0 CPU preflight | 0 |
| S0 pilot and qualification | 6 |
| S1 · H1c routing | 14 |
| S2 · H3 feedback | 8 |
| S3 · H4 shadow replay | 3 |
| S4 · Native MoE | 10 |
| Recovery, reruns and final evaluation | 7 |
| **Total** | **48** |

The 48 GPU-hours cap first-round engineering screening. H5 receives zero GPU-hours in this round. H2, H9, H5 and confirmation require separate budgets. Confirmation also needs power analysis and a fresh sealed evaluation set.

## Report and release materials

| Material | What to use it for |
| --- | --- |
| [English report PDF](HS-MoE_v4.5_Technical_Report_EN.pdf) · [Markdown](report/v4.5/technical-report.en.md) · [Chinese PDF](HS-MoE_v4.5_技术研究报告.pdf) | Pages 12–13 cover budgets, statistics and the data contract. Pages 14–15 explain the literature. Page 16 lists acceptance criteria |
| [Report index and clarifications](report/v4.5/index.md) | Navigate the Chinese source chapters and check H1c slot counts and budget scope |
| [Overview](report/v4.5/front.md) · [Hypotheses](report/v4.5/hypotheses.md) · [Parameter ledger](report/v4.5/systems.md) · [Protocol](report/v4.5/protocol.md) · [Acceptance criteria](report/v4.5/close.md) | Read individual chapters in Chinese |
| [Research supplement](report/v4.5/supplement/research.en.md) · [中文](report/v4.5/supplement/research.zh.md) · [Evidence review](report/v4.5/supplement/evidence.md) | Proposed independent tests of task construction and method evolution across six domains, with four weeks of observation and five budget-matched replay arms. These experiments are pending and costs are tracked separately |
| [Changelog](CHANGELOG.md) · [Release notes](RELEASE_NOTES.md) · [Publishing guide](docs/publishing_guide.en.md) · [中文](docs/publishing_guide.md) | Trace release changes and prepare a citation |
| [v4.4 PDF](HS-MoE_v4.4_技术研究报告.pdf) · [Source](v44_report.md) · [Legacy contract](schema/data_contract_mvp.json) · [Legacy example](schema/example_record.json) | Use the legacy contract for v4.4. Its CPU conversion is illustrative. v4.5 records actual device use |

## Reporting results

Give the version, stage, hypothesis, arm, replication unit and supporting records in the [English](.github/ISSUE_TEMPLATE/criteria_regression.en.md) or [Chinese](.github/ISSUE_TEMPLATE/criteria_regression.md) template. For a threshold change, include both the proposed value and supporting evidence.

## References

LILINPING is the sole author. Cite the v4.5 protocol or contract using the preferred report in [CITATION.cff](CITATION.cff). For the supplement use the [v4.5.1 version DOI](https://doi.org/10.5281/zenodo.24991529) or [BibTeX](HS-MoE-v4.5.1.bib).

See [the literature notes](report/v4.5/literature.md) for what the external results support and where their conditions differ. The earlier reading list includes [BAR](https://arxiv.org/abs/2604.18473) · [MaskCoFT](https://arxiv.org/abs/2609.34077) · [Bevy](https://arxiv.org/abs/2611.04794) · [Stale-Document Poisoning](https://arxiv.org/abs/2609.31342) · [EMO](https://arxiv.org/abs/2605.06663).

## License

[Creative Commons Attribution-ShareAlike 4.0](LICENSE) (CC BY-SA 4.0).
