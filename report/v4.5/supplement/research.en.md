# HS-MoE v4.5 research supplement

## Task construction and method evolution in personal workflows

[简体中文](research.zh.md) · [Report index and clarifications](../index.md) · [Evidence review](evidence.md)

**Status, 2026-12-09.** This v4.5.1 supplement proposes a CPU-first protocol with optional authorized model API calls and no model training. The four-week study and paired replays are pending. The published v4.5 technical report specifies GPU experiments on model internals. Its original texts, budget, and acceptance thresholds govern those experiments. The unit of intervention here is the application workflow. A result on either track below has no bearing on the original H1c, H3, or H4 without separate evidence.

## 1. Independent research tracks

| Track | Intervention | Main comparison | Evidence that would count against the hypothesis |
| --- | --- | --- | --- |
| **C. Central constructor** | Compile a task intake into a bounded plan with steps, dependencies, authorized tool inputs, acceptance checks, and a stop or handoff condition. Select from a pinned registry by deterministic applicability rules, with the operator retaining approval. | Within the same low-cost model, tool policy, and pinned method set, compare task-specific construction with a fixed domain workflow. In the five-arm study, compare the complete A4 system with A1–A3 and A5. | With methods held fixed, both strict success and all-in cost miss their registered improvement criteria, or supervision, rework, or authority violations exceed their tolerances. An A4 win alone leaves the contribution of construction unresolved. |
| **E. Method evolution** | Record candidate changes with source and license. Admit only after tests and operator review. Version changes and retire or roll back regressions. | Hold constructor, model, budgets, and tools fixed. Replay a frozen week-one registry against a later evolved snapshot on sealed, paired tasks. Attribute only the difference between eligible snapshots. | Gains disappear on sealed families, fewer tasks qualify, old workflows regress, or licensing, review, learning, and maintenance costs absorb any savings. A functioning router provides no evidence that evolution helped. |

For C, hold the method set, method content, and cap on injected procedural context fixed, then toggle plan construction only. Give both variants the same preassigned methods in this ablation. Test dynamic method selection separately with the constructor held fixed before attributing a gain to selection. For E, start both replay branches from the same week-one registry and account for all evolution work in the evolved branch. Record candidate rejection, version changes, and rollback even when the resulting library is unchanged.

### Workflow and method lifecycle

1. Freeze task intent, inputs, time window, allowed actions, requested artifact, and independent acceptance checks before routing. Convert dependencies into a reviewable task plan.
2. Resolve eligible methods against domain, environment, scope, dependencies, license, tool availability, and active version. Start with deterministic routing and allow an explicit unmet prerequisite or human handoff.
3. Execute approved task steps against the common tool policy. Persist the plan, route, model and tool calls, verified artifacts, failed attempts, and final verdict. Reuse artifacts only after checking source versions and acceptance conditions.
4. Record pain points from eligible development tasks. A method change stores the method key and version, provenance and license, applicability and exclusions, reproducible examples, regression tests, dependencies, review outcome, and rollback target. Run tests, review the change, and publish it to the next local snapshot only after acceptance. Keep rejected, retired, and rolled-back versions in the ledger.

## 2. Domain coverage and acceptance

Build an authorized personal task inventory across six domains. Freeze acceptance rubrics and fixture revisions before assignment. Each rubric specifies hard pass criteria, critical errors, and independent evidence. A partial result remains visible in the ledger.

| Domain | Representative task | Evidence for acceptance |
| --- | --- | --- |
| Frontend | Implement a scoped interface change in a local fixture | Repeatable desktop and mobile checks, interaction and keyboard checks, preserved existing behavior |
| Python | Build or fix a small CLI or data transformation | Given-input tests, expected failures and outputs, reproducible environment |
| Video | Produce a short edit or captioned clip from licensed inputs | Correct duration, cuts, captions and export constraints, manual review against the brief |
| SEO | Diagnose a controlled page or site snapshot | Traceable source evidence, date-aware observations, reproducible checks, actionable outputs scored against the rubric |
| Games | Implement a small playable mechanic in a local original project | Deterministic input and state checks, runnable playthrough, manual check against the design brief |
| AI agents | Implement a bounded workflow against fixtures or approved integrations | Correct tool arguments, observable outcomes, permission checks, recovery and stop behavior |

Use local fixtures or explicitly approved inputs. Store task IDs and sanitized evidence summaries locally. Transfer only the fields approved for the specified method, model, and tool. The first cohort focuses on personal workflows. A study of nontechnical users or enterprise workflows requires its own rubric, permissions, and sampling frame.

## 3. Five comparison arms and common budget

| Arm | Configuration |
| --- | --- |
| A1 | Low-cost model with the task brief and shared tools, no added procedural skills. |
| A2 | Same low-cost model with a frozen domain workflow selected before the run. |
| A3 | Same low-cost model with a pinned open-source agent harness. Candidate for eligible command-line fixtures is mini-SWE-agent with its model and environment adapted to the common policy. |
| A4 | Same low-cost model with the central constructor and a versioned method registry. |
| A5 | Pinned flagship model with A1's unassisted workflow and the same tool budget. |

For each task block, preregister the allowed read and write scope, permitted tools and network access, per-tool call and compute caps, model call and token limits, wall-clock stop, and human intervention allowance. Use equivalent artifacts, tools and scoring. Model monetary costs are measured at observed rates because equal tool budgets can yield different bills. Record provider, requested model, returned model identifier if available, sampling settings, harness commit and configuration, environment, artifacts, and budget consumed. Count system retries, warm-up, failed calls, and operator work. Disable automatic cross-model fallback in the primary comparison. Mark unsupported A3 cells before assignment and report the eligible denominator. Any domain-specific substitute must be pinned and registered before outcomes are seen. Evaluate all five arms together only on the common eligible task set.

## 4. Baseline, four weeks, and paired replay

- **Baseline before week 1.** Inventory eligible personal tasks and collect time, cost, and acceptance with the current workflow. Run one fixture per domain as a logging and rubric check where feasible. Label fixtures as synthetic and report real baselines separately. Freeze assignment blocks, initial method registry, rubrics, rates, and limits before comparing arms.
- **Week 1.** Use blocked assignment by domain and expected difficulty for new eligible tasks. Log intake, difficulty, method use, supervision and final acceptance. Freeze the initial registry and record its digest. Review logging completeness before admitting changes.
- **Week 2.** Continue assignments and derive candidate methods only from authorized development tasks. Verify prerequisites, measure learning and configuration time, and regression-test candidate changes before a versioned admission.
- **Week 3.** Continue observation with the registered assignment rule. Challenge changed methods on development variants from different projects or templates. Audit interventions and record upkeep, rejected candidates, and rollback work. Seal the later snapshot before replay.
- **Week 4.** Complete live observations and replay each held-out family with the five configurations where eligible. On the same frozen inputs, also run the construction ablation and the frozen-versus-evolved registry comparison. Randomize run order within a block, reset workspaces and agent state, blind scoring to the arm where feasible, and preserve rejected, failed, stopped, and missing runs.

Use distinct development and sealed replay families. Deduplicate historical tasks before grouping by project, template, source and ability tested. Freeze redacted fixtures, acceptance harnesses and starter state before assignment. A pilot target is two independent sealed families per domain (12 families), giving up to 60 five-arm runs before ablations. Track recruitment and unsupported or skipped cells explicitly. If resources cannot cover incomplete groups, defer them as blocks or report them separately under a registered rule. Cluster paired estimates by task family. Show domain denominators, uncertainty, ordering and carryover sensitivity. This personal four-week study estimates one operator's workflow outcomes. Independent operators and sealed tasks are needed for broader claims.

## 5. Outcomes, attribution, and decisions

- **Output quality.** Register hard pass checks and record strict first-pass and within-budget final acceptance, partial success, critical regressions, failures, and missing runs. Score using the same tests and blinded manual rubric where possible. Retain timestamps and artifacts.
- **Operator effort.** Log active minutes separately for original work, supervision, review, rework, one-time learning and configuration, and maintenance. Log elapsed time and waiting separately to avoid double counting. Collect post-task mental effort on a 1–7 anchored scale, with 1 for minimal effort and 7 for very high effort. Self-reported effort and observed minutes are separate measurements.
- **Cost.** Charge model and tool calls, local compute and data costs, failed and interrupted runs, paid review and operator time, configuration and learning, and method maintenance and rollback. Use one logged rate card and a preregistered amortization horizon. Show all-in and recurring views with sensitivity to time valuation and amortization. Report total arm cost divided by strict within-budget acceptances. Include cost from failed attempts in the numerator. Report zero acceptances as an undefined ratio alongside actual cost and attempt count.
- **Attribution.** Label contributions as base model, external model, deterministic tool, retrieval source, method, or person, allowing multiple contributors. Separately label deterministic results handed to models and human-verified outputs. Record actual invocations and provenance. An agent-level improvement supports a system claim. Estimating the contribution of one component requires a matched intervention. External service success belongs to system performance with its dependency, cost, and permissions recorded.
- **Pilot decision.** Register practical quality and cost margins before assignment. As a proposed local rule, investigate a claim further if the paired strict success point estimate improves by at least 5 percentage points with a cost ratio at most 1.0, or if all-in cost per acceptance falls by at least 10% and the point estimate of the strict success difference exceeds −2 percentage points. Review results across the six domains and require no attributable critical violation. Report point estimates and paired uncertainty. An interval spanning both meaningful benefit and harm leaves the hypothesis unresolved. A later confirmatory study requires separately planned sample size, power, and preregistered interval criteria. The original v4.5 GPU experiments use their own thresholds.

The first phase tests simple routing and observable method changes. A strong/weak learned router and a training controller are later interventions, conditional on the fixed-policy and method-evolution results. Eligibility checks, execution adapters and logs are the scope of the separate experiment project. This supplement supplies the research protocol and shared interpretation.
