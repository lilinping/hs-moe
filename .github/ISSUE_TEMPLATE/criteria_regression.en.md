---
name: Criteria recheck
about: Report HS-MoE v4.5 comparisons, costs, and acceptance results
---

# Criteria recheck

Follow pages 12–13 and 16 of `HS-MoE_v4.5_技术研究报告.pdf` in the repository and attach a run record conforming to `schema/data_contract_v45.json`.

## Basics

- Report version and page <!-- For example, v4.5, pages 12–13 -->
- Stage and type of evaluation <!-- S0–S4 or a separate study, first-round triage or confirmation -->
- Hypothesis and all arms <!-- For example, H1c / hierarchical and flat, H4 / vanilla RAG, single-time, and dual-time -->
- Track and applicable anchor <!-- Track A / Track B, evolution, physics, or not applicable -->

## Experimental setup

- Code commit, model and tokenizer revisions, hardware, and runtime
- Routing or service configuration, checkpoint, and parent version
- Preregistered pair identifiers, seeds, or applicable replication units <!-- Event clusters for H4, independent arrival streams or user clusters for caching -->
- Data snapshot and hash, license and authorization, split, and independent verification
- Preregistered primary comparison, quality threshold, sealed-set hash, resource cap, and stopping rule
- For temporal trials, applicable time `t`, visibility cutoff `a`, and arrival order

## Results and costs

| Arm and paired unit | Primary metric and difference | Weakest domain, old domains, or applicable service metrics | Device time, wait time, and applicable link bytes | Status |
|---|---|---|---|---|
|  |  |  |  |  |

For paired triage, report results by seed and task, effect direction, and consistency. For confirmation, attach the power analysis, sealed evaluation set, and applicable simultaneous intervals. Itemize probes, replay, calibration, evaluation, recovery, and reruns by stage. Retain actual cumulative consumption for right-censored cost-to-quality records.

## Acceptance result

- [ ] PASS · Met the preregistered threshold for this stage and hypothesis
- [ ] FAIL · Missed a measured threshold or triggered a hard failure
- [ ] INCONCLUSIVE · Insufficient evidence or inconsistent paired directions
- [ ] BUDGET_STOP / EARLY_STOP / NOT_RUN · Specify the status and reason

Record failures, missing runs, and right censoring. Report authorization breaches, future-evidence leakage, numerical equivalence failures, and rollback failures as hard failures. Record fully resident OOM separately as a capacity result in native MoE inference.

## Attachments

- [ ] Preregistered configuration, run record, and raw metrics
- [ ] Applicable version approval, canary, dependency, rollback, and recovery records
