# HS-MoE v4.5 · Hierarchical Streaming Mixture-of-Experts

**HS-MoE is a research project on lowering the cost of AI without sacrificing answer quality.** It provides a technical report, controlled experiment designs and checks for the data behind a result.

[简体中文](README.zh-CN.md) · [Technical report (PDF)](HS-MoE_v4.5_Technical_Report_EN.pdf) · [Report index](report/v4.5/index.md) · [Research guide](README.en.md) · [CPU preflight](docs/S0_checklist.en.md)

| Research question | How the experiment tests it |
| --- | --- |
| Can the system reuse prior answers without repeating stale facts? | Compare retrieval methods on the same questions, including corrections and facts that only became available later. |
| Could a model spend less work choosing the right experts? | Compare choosing a group and then a specialist with choosing directly from all experts at equal capacity. |
| Does a cheaper run still deliver the same quality? | Match budgets, record failed attempts and measure quality alongside compute and inference costs. |

**Research status** — The current release documents how to run and audit the experiments. GPU training and inference results are pending.

[Archived report and supplement on Zenodo](https://doi.org/10.5281/zenodo.24991529) · [v4.5.1 release](https://github.com/lilinping/hs-moe/releases/tag/v4.5.1)

**Example of a record check.** The [H4 example](schema/example_record_v45.json) passes as a synthetic record. Change only its label to a real run and the checker flags **five missing values**. This checks the record’s structure. GPU training and inference experiments are still pending, so the project has no measured cost or quality gains to report.

Try it at the repository root with Python 3.11 or later on macOS or Linux. The [checker](schema/check_records.py) works offline after installing the validator. On Windows, use `.venv\Scripts\python.exe` in place of `.venv/bin/python`.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install 'jsonschema[format-nongpl]>=4.18,<5'
.venv/bin/python schema/check_records.py
```

Look for `NOT_RUN None` and `Relabeled run rejected on 5 fields`. A real run would need a code revision, a data snapshot and hash, a license and authorization. The example stays unchanged on disk. Use `.venv/bin/python schema/check_records.py my_record.json` to check a local v4.5 record. Add `--legacy` for v4.4.

**Research status.** The [repository snapshot](RELEASE_NOTES.md#record-checks-2026-12-31) adds record validation to the v4.5 protocol and v4.5.1 supplement. Use the protocol’s thresholds to plan a test. Keep estimates and findings from other studies separate from your measurements.

## Read a run record without a GPU

For a quick inspection without installing dependencies, use Python 3 at the repository root to read the [synthetic H4 example](schema/example_record_v45.json) against the [v4.5 contract](schema/data_contract_v45.json).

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

The example contains the required top-level fields and declares the expected protocol version. `NOT_RUN` explains why the primary metric is missing. Treat it as unknown. This quick check covers two structural conditions. Full validation requires a JSON Schema Draft 2020-12 validator.

## How to evaluate a claim

1. Pick a hypothesis in the [technical report](report/v4.5/technical-report.en.md) and write down the control, replication unit and a result that would refute it.
2. Follow the [S0 checklist](docs/S0_checklist.en.md). Pin the data, model and code revisions, permissions, paired seeds or other replication units, minimum scope and stopping rules.
3. Record outcomes, failures, missing runs and right-censored costs. Use the [recheck template](.github/ISSUE_TEMPLATE/criteria_regression.en.md) for a reproducible disagreement.

Suppose a correction about Monday arrives on Wednesday. Can a retrieval system answer a question using only what was visible on Monday? H4 first filters by permission, then checks the fact's effective time and the evidence visibility cutoff. With a Monday cutoff, the Wednesday correction must stay hidden. With a later cutoff, it may be eligible for the same Monday question. A permission violation or a leak from the future is a hard failure.

## Validation design

| Research question | Comparison | Evidence to collect |
| --- | --- | --- |
| Track A · H4 temporal knowledge | Replay the same event clusters through ordinary RAG, a single-time filter and a dual-time Temporal Knowledge Engine | Time-consistent correctness, false training triggers per thousand requests and recall of genuine capability gaps |
| Track B · [H1c routing](report/v4.5/technical-report.en.md#h1c-primary-comparison-at-equal-capacity) | On each of four injection layers, choose a department and one of its three roles, or choose two of the same eight equal-width slots with a flat router | Hold capacity and active slot count fixed. The [index](report/v4.5/index.md) explains the two shared and six role slots |
| Track B · H3 feedback | Compare fixed allocation, loss sampling and sustained capability-error feedback at equal budgets | Paired evaluation records, including generation and scoring costs |
| Native MoE inference | Use the same checkpoint to test capacity and weight caching separately | Peak HBM, weight bytes transferred and service metrics |

The protocol specifies Qwen3-0.6B-Base for smoke tests and Qwen3-1.7B-Base for screening. H8 starts with CPU ablations. H6a/b and H7 start with CPU or trace screening. Evaluate the evolution and physical anchors independently.

## What the record checker catches

We ran the [original quick example](https://github.com/lilinping/hs-moe/blob/de3996ba8599a8a81011b1ecb3f4ebde6cd9ffe1/README.md#read-a-run-record-without-a-gpu) and the [current checker](schema/check_records.py) offline on the same [synthetic H4 record](schema/example_record_v45.json) and v4.5 schema. In the second row, we changed only `record_kind` from `synthetic_fixture` to `run`.

| Input | Original quick example | Current checker |
| --- | --- | --- |
| Original synthetic record | Prints `NOT_RUN None` and exits successfully | Accepts the record as synthetic |
| Same record labeled as a real run | Still prints `NOT_RUN None` and exits successfully | Rejects it because code revision, data snapshot, hash, license and authorization are missing |

The quick example checks required top-level fields and the protocol version. The checker also applies the schema rules for real runs. Answer quality and compute savings still need to be measured in experiments. [See the offline demo output](#offline-demo-output).

### Offline demo output

After the setup above, run `.venv/bin/python schema/check_records.py`. The bundled demo changes the label in memory and prints these lines.

```text
Relabeled run rejected on 5 fields
data.authorization
data.data_hash
data.license
data.snapshot
protocol.fixed_revisions.code
```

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
