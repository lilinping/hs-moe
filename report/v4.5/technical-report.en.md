# HS-MoE v4.5

## Hierarchical Streaming Mixture-of-Experts

Technical Research Report

Dual-Track Validation and a Staged Experimental Protocol

LILINPING · 8 December 2026

### Research objective

Test whether reusing established outputs, tracking temporal knowledge, organizing experts hierarchically, and training on capability gaps can lower the lifecycle cost of completing equivalent tasks under quality, timeliness, and safety constraints. Test the hierarchical topology, training order, and caching strategies against simple baselines that can falsify the proposed benefits.

| Scope | First-round plan |
| --- | --- |
| Track A · System layer | Evaluate dual-time knowledge and admission to training. Start with paired shadow replay on event streams and retain an independent delivery path. |
| Track B · Neural-computation layer | Run smoke tests at 0.6B. At 1.7B, compare hierarchical and flat routing and evaluate budget allocation driven by capability error. |
| Native MoE inference subproject | Evaluate residency and offloading separately from weight caching on the same native checkpoint. Assess inference separately from the evolution anchor. |
| 48 GPU·h cap | Includes first-round warm-up, training, calibration, evaluation, and reruns. Schedule the formal lifecycle comparison, training offloading, and confirmatory statistics for separate stages. |

**Report status.** This report presents a research design and experimental protocol. GPU training and inference results are pending. Reported numbers are parameter estimates, proposed preregistration thresholds, or attributed empirical findings from external work.

# Research Questions, Prior Hypotheses, and Scope

Evaluate Track A (verifiable knowledge, a repository of reusable outputs, tools, and external-model routing) and Track B (a shared model, local experts, and gates) separately. Each component may continue, narrow in scope, or stop according to its own controlled comparison. The integrated lifecycle study uses components that have passed their individual criteria. Resource management spans both tracks and uses independent evidence for performance and capacity.

| Research topic | Inherited v4.3 hypotheses | v4.5 plan and location |
| --- | --- | --- |
| H-Sys · System layer | H4 temporal knowledge, reuse, and training admission | Paired shadow replay by event cluster in the first round. Page 4. |
| H-Mod · Modules and learning | H1 structure and independent updates, H3 capability feedback, H9 staged and continual training | Prioritize H1c and H3 in the first round. Stage dedicated tests of H1b, H1d, H1e, and H9 separately. Pages 5-6 and 8. |
| H-Pool · Candidate pools | H6a/b logical pools and expansion, H6d training-induced modularity, H7 coordinators | Screen candidate replay and lightweight coordinators at low cost. Use separate controls for training-induced modularity and learned coordinators. Page 7. |
| H-Cache · Residency and caching | H2 training offloading, H6c inference offloading, H8 historical working sets | Assess native inference capacity and caching separately. Start authorized history with a factorial ablation on traces. Defer H2 training evaluation to its own study. Pages 8-10. |
| H-Life · Lifecycle | H5 aggregate end-to-end cost | Establish a verifiable ledger in the first round. Budget formal training and maintenance comparisons separately. Page 11. |

Page 3 describes the interface between the system and the neural model. Pages 12-13 specify budget, statistics, and the data contract. Pages 14-15 state the conclusions supported by 6 primary papers. Page 16 gives acceptance and scale-up criteria.

### Basis for this version

This version builds on the expanded review, experimental protocol, and references of the full v4.3 report (72 pages) and the dual-track, dual-anchor design of v4.4 (9 pages). The main text specifies the current round. The derivations and full references are available in v4.3. Page references to earlier versions use the physical PDF page numbers.

# System Architecture and Resource Accounting

### From request to escalation

Determine the task, permissions, applicable time, and independent acceptance criteria. Revalidate established outputs that meet the conditions for reuse. Retrieve and verify evidence when the task needs new facts, and call a tool when a deterministic algorithm is available. If the task remains unresolved, evaluate internal experts and authorized external models against cost and quality constraints. Decline or route to human review when safe completion is infeasible. Admit a capability gap to the candidate training queue only after ruling out remediable causes and reproducing the gap in independent probes. Register verifiable outputs with their snapshots, dependencies, and applicability conditions for later reuse.

### Three routing levels and two sets

Task-level scheduling selects initial candidate departments. Step-level scheduling may enlist other departments within the permission boundary using verified intermediate results. Each layer's internal gate selects execution slots from eligible candidates. The management tree tracks permissions, versions, and responsibilities. The capability graph supports authorized cross-domain composition. Independent models compose through structured results, evidence, and verification contracts. Local experts within a shared backbone connect through a fixed residual interface.

In the first-round H1c experiment, retain the backbone FFN at 4 specified layers and add branches of equal width. Each layer output sums the input residual, the backbone FFN output, and the weighted outputs of the 2 selected branches. The hierarchical arm selects a department before selecting a role. The flat arm selects the top 2 from 8 slots. Both arms use the same gate architecture and paired initialization, then train separately. Apply softmax over the 2 selected slots. Match slot size, warm-up, and load-balancing loss.

| Metric | Accounting rule |
| --- | --- |
| Total parameters | Global unique parameters, counting shared weights once. |
| Candidate parameters | Union of parameters in eligible slots per request and step. |
| Resident parameters | Tensors resident on a specified device at a specified time. Count physical copies separately for each device. |
| Activated parameters | Shared-path and selected-expert parameters actually used in compute per token and layer. |
| Accessed union | Unique layer-expert blocks accessed by a request or batch. |
| Trainable parameters | Parameters the run may update and maintain training state for. A frozen backbone may still participate in backpropagation. |

Maintain the logical candidate set and the device-resident set independently. Cache hits affect waiting and transfers. Hold the realized execution path fixed in physical cache comparisons. Evaluate changes to the candidate set or execution path in the H-Pool quality comparison.

# Temporal Knowledge and Training Admission (H4 / H-Sys)

H4 tests whether the Temporal Knowledge Engine (TKE) improves time-consistent correctness, reduces false training triggers, and maintains recall on genuine capability gaps. The fact-validity time t identifies when the fact applies. The evidence visibility cutoff a determines which evidence is available as of that time. Enforce permissions first, then check both times against intervals that include their start and exclude their end. Preserve provenance for fact retractions, corrections, and dependency updates, and invalidate retrieval caches and dependent outputs. State uncertainty when evidence is insufficient or a conflict remains unresolved.

## Paired replay and interventions

| Experiment | Paired controls | Constraints |
| --- | --- | --- |
| Temporal consistency | Vanilla RAG, RAG filtered on t alone, and full dual-time TKE | Match the base model, document pool, retriever, evidence token budget, and call limit. |
| Component contributions | Disable conflict checking or dependency invalidation individually in the same TKE. Enable output reuse or deterministic tool routing one factor at a time. | Match visible facts, permissions, and outputs available for initial reuse. Change one factor at a time. |
| Training admission | Compare temporal RAG with conventional thresholds and TKE with diagnostics. Pair diagnostics on and off within each retrieval configuration. | Match requests, tool permissions, and recheck counts. Use blinded scoring and prevent answer leakage during diagnosis. |

The event stream covers delayed effective dates, corrections, conflicts, outdated documents, withdrawals, permission changes, and unanswerable cases. Pair independently annotated event clusters and freeze source snapshots, times, the query pool, and answers. Score the answer, citation location, and the evidence validity period. Report false citation rate, abstention coverage, p95 update-to-retrieval latency, and indexing cost separately. Evaluate explicit invalidation markers as a defensive ablation independently of permission filtering and source verification.

## From failure samples to training candidates

Under a fixed protocol, provide verified facts, a known eligible route, and the deterministic tool result in separate interventions. Recheck the interaction when needed. Investigate retrieval when facts are unavailable or dependencies were left active. Repair routing or the tool if switching it resolves the failure. Quarantine samples with verifier defects, an unclear objective, or an unresolved cause. Count a reproducible error with a reliable target as a genuine capability gap once the other causes have been ruled out. Then review expected training benefit and data permission. Keep human annotation independent of training, threshold tuning, and primary evaluation.

Preregister 3 directions for confirmation. For full TKE versus vanilla RAG, the point estimate of the time-consistent accuracy difference must be at least +5 pp, with an adjusted interval lower bound above 0. The lower bound for genuine-gap recall must exceed −2 pp. The upper bound for the difference in false triggers per thousand requests must be below 0. Report denominators, event clusters, and intervals separately. If a constraint fails, narrow the corresponding component or continue diagnosis. Use the first-round 3 GPU·h for shadow replay and scoring. Record trigger decisions and actual replay cost. Evaluate training savings in later live runs.

# Capability Error and Training Budget Allocation (H3)

H3 tests whether persistent capability errors improve training allocation at equal cost. Use tasks with fixed facts, automatically checkable answers, and no need for external retrieval. Hold the initial model, candidate data pool, order of arrival, replay and composition shares, effective target tokens, and probe budget fixed. Reserve a distribution-shift window and an independent sealed evaluation set.

| Equal-budget strategy | Independent variable |
| --- | --- |
| Fixed allocation | Allocate the remaining budget in each window using preregistered skill proportions. |
| Loss-based sampling | Standardize per-domain cross-entropy using independent pilot data, then smooth the values before allocating. |
| Capability-error feedback | Allocate using each gap between strict task accuracy and its target and a conservative estimate of gain per unit cost. |

Use the 4,608-probe cap from v4.3 page 33. It covers 3 strategies × 2 paired seeds × 8 windows × 6 categories × 16 items, with up to 64 generated tokens per probe. Measure prefill, decoding, and scoring in S0. Charge probes, evaluation, and training to the 8 GPU·h budget. If a run is projected to exceed the cap, reduce it symmetrically before execution and record unfinished work and reasons. The 16 items per category support coarse feedback. Report per-seed results and missing observations, and analyze power separately for confirmation.

## Feedback rule and criteria

Activate feedback only when consecutive independent probes support a persistent gap. The domain error is eᵢ = max(0, target accuracy τᵢ − smoothed accuracy − deadband ε). Multiply the domain error by the preregistered task weight and a nonnegative confidence lower bound on the quality gain from an additional training block. Divide by the block's measured cost and normalize the resulting scores to allocate the remaining budget. Apply floors, per-window caps, rate-of-change constraints, and data availability limits. Fall back to the fixed proportions when observations are missing, evidence is insufficient, or all weights are zero. Record the trigger reason, probe version, and actual allocation. Score the sealed set after the configuration is frozen.

Use the lowest strict accuracy across record filtering, field consolidation, string rewriting, and integer-sequence transformation as the primary metric. The probes also cover stable sorting and reduction of bracket or symbol sequences. Report these and cross-domain composition separately. Recompute the weakest skill in each arm during resampling. To confirm H3, capability-error feedback must beat each baseline by at least +3 pp in point estimate, with simultaneous interval lower bounds above 0 and a worst legacy-domain difference lower bound above −2 pp. Treat the mechanism as unresolved if it activated in too few windows. Stop scaling when sufficient evidence rules out a benefit.

## Production scheduling

Check for a persistent gap, permission, independent acceptance criteria, and existing low-cost remedies before estimating a lower bound on demand-side benefit. Include training, validation, calibration, and maintenance costs. Allocate zero when no eligible candidates remain and cap exploration separately. Tool changes and fallback for an individual task, runtime load-based routing, and long-term weight updates operate on different timescales and have distinct owners. Start capability feedback with a simple rule. Compare more complex control methods only after measuring a response and reproducing the evidence.

# Hierarchical Structure and Training Order (H1 / H9)

Use the evolution anchor to screen structure before deciding whether to investigate update order. On 0.6B, exercise routing and gradients at 4 injection layers. On 1.7B, run the primary H1c screen. Set local thresholds using the preregistered configuration and pilot results.

## H1c primary comparison at equal capacity

Each injection layer has 2 department-shared slots and 6 role slots at equal width. The hierarchical arm selects 1 department slot and then 1 of that department's 3 role slots. The flat arm selects the top 2 of 8 slots. Both arms use the same bias-free 8-slot gate architecture, paired initialization, and separate training. Apply softmax over the selected slots. Match warm-up, effective tokens, compute caps, and load-balancing loss. Account for every token and flag any drops. After forced rotation and warm-up with zero-initialized down projections, confirm gradient flow to every branch. The primary comparison estimates the combined effect of the structural constraint. Estimate individual contributions in separate ablations.

Start warm-up with fixed weights and balanced slot coverage, then release forced routing. At zero output, inspect task gradients for the down projections, other projections, and gate separately, isolating the load-balancing loss. H1a records the rate of routing-path divergence. Reserve H1d independent conditional gating and H1e cross-department multi-role selection for later ablations. H1c targets +3 pp in point estimate on the sealed cross-domain set, an adjusted interval lower bound above 0, and a worst legacy-domain difference lower bound above −2 pp. Reserve 14 GPU·h for complete pairs in the first round.

| Modular capability | Controls and intervention |
| --- | --- |
| Separability | With the same checkpoint and activation count, compare the full eligible pool, a small domain pool, and a random eligible pool of the same size. |
| Replaceability | Swap versions in the same layer and slot. Test with the old gate and with a recalibrated gate separately and check non-target domains. |
| Composability | Fix experts and activation budgets. Evaluate cross-skill tasks with previously unseen orders and templates independently. |

## H1b / H9 follow-up order comparison at fixed topology

| Arm | Training order |
| --- | --- |
| T0 | Jointly update the role branches and 8-slot gate from the same warm-up checkpoint. |
| T1 | Update the same role branches locally, then freeze them and calibrate the same gate module. |
| T2 | Add a connection or alignment module to T1. Report additional parameters, actual compute, and cost separately. |
| T3 | Use attribution to constrain joint calibration after T1. Measure its incremental benefit when component compatibility fails. |

Freeze the backbone and department-shared layers in T0 and T1. Fix data visibility, total effective tokens, and evaluation frequency. Record samples seen and update counts by parameter group. Report both the equal-token endpoint and the cumulative cost to reach matched quality, with right censoring where applicable. After locking the order, use matched controls for mask co-adaptation, selective unfreezing, and whitened prototypes. Record the scope of shared-layer updates and additional parameters and data. Confirmation targets a reduction of at least 15% in the point estimate of cumulative device cost at matched quality, with interval support and noninferiority lower bounds above −2 pp on both legacy and cross-domain tasks. Retain joint training as the primary strategy if calibration offsets the benefit or coordination fails.

# Candidate Pools and Virtual Coordinators (H6 / H7)

The management tree handles versions, permissions, writes, and budgets. The capability graph records many-to-many relationships between skills and experts, dependencies, alternatives, and temporary assignments. Start with a CPU index, rules, or a lightweight classifier as the virtual coordinator that proposes eligible candidates. Token-level gating operates at the lower layer and can select only authorized slots. If eligible candidates are insufficient, follow preregistered rules to expand, fall back to the full eligible pool, or explicitly degrade service. Record candidate recall and fallback and retry costs, and cap expansions.

## Logical pool and training comparisons

| Subhypothesis | Controls and criteria |
| --- | --- |
| H6a · Initial small pool | Use the same checkpoint for R0 (full eligible pool), R1 (fixed department), and R2 (pool predicted from the current input). The adjusted lower bound of the strict success difference for R2 versus R0 must exceed −1 pp. The realized working set must shrink by at least 20% in point estimate. Report candidate size separately. |
| H6b · Dynamic expansion | R3 expands R2 by task step and records fallbacks. Relative to R1 and R2 on the preregistered cross-domain subset, require a point estimate of at least +3 pp and an interval lower bound above 0. Maintain noninferiority to R0 at −2 pp. |
| Capability diagnosis | Add a random eligible pool of the same size. Full-pool offline traces may serve as a coverage reference. Mask future information when evaluating tasks. |
| H6d · Training-induced modularity | Later, compare full-pool, restricted-pool, and dynamic-composition training at equal effective tokens and compute. Report quality and residency curves. |

In frozen-checkpoint comparisons, match the gate, activation count, precision, arrival stream, permissions, and decoding. Report candidate recall both as coverage of full-pool traces and as recall of independently annotated capability requirements. Narrow the domain-partition hypothesis if domain pools show no stable difference from random pools. Evaluate H6c weight residency separately under fixed routing and numerical equivalence.

## Testing coordinators against simple routing

| Arm | Implementation |
| --- | --- |
| M0 | Original routing over the full eligible pool. |
| M1 | Direct task-vector lookup or a shared lightweight classifier. |
| M2 | A software coordinator organized as a tree. |
| M3 | M2 plus direct capability-graph connections and limited temporary assignments. |
| M4 | M3 plus a learned coordinator. Start only after locating a bottleneck in M3. |

Match pool sizes, information permissions, activation counts, and fallback rules across restricted arms. Keep the full eligible pool in the full-pool baseline. Account for CPU and GPU time, queuing, end-to-end p95 latency, the weakest domain, fallback rate, and cost per successful task consistently. To confirm against the strongest preregistered simple baseline, require lower bounds above −1 pp for strict success and above −2 pp for cross-domain accuracy. Require at least a 10% reduction in the point estimate of cost per success, with interval support. Remove levels whose management or fallback costs erase their benefits. The first round commits to CPU indexing and trace screening. Live rechecks that change realized routes must meet the additional conditions on page 12. Budget H6d and M4 training separately.

# History-Based Prefetching and Versioned Streaming Updates (H8 / H9)

## H8 separate ablation of history and concurrent interleaving

Share weights through a common cache. Use personal history only as an authorized soft prediction signal, with expert selection and permissions fixed. Give priority to the current task and revert to a task-level strategy when history is unauthorized, unavailable at cold start, withdrawn, or drifting. Authorize cache optimization, personalized answering, and training reuse separately. Retain permitted statistics by default and isolate private KV state and adapters by tenant.

| Arm | Concurrent interleaving | Authorized user history |
| --- | --- | --- |
| C00 · Current-task baseline | Off | Off |
| C01 · History only | Off | On |
| C10 · Interleaving only | On | Off |
| C11 · Interleaving with history | On | On |

Keep LRU/LFU, frequency-based admission, and global prediction among the baselines. Fix the external arrival stream, per-request expert order by layer, byte capacity, and prefetch budget in CPU replay. Interleaving changes the service order of ready blocks. Recheck real concurrency and output equivalence with identical decoding. Split history by time and shuffle user attribution for a negative control. Cover cold starts, abrupt switches, concurrent long and short requests, and low locality. Estimate the incremental value of history with C01 versus C00 and C11 versus C10, then report the difference between those effects. Record the byte hit rate, bytes actually loaded, wasted prefetch, evictions, and page 10 service metrics separately. For confirmation against the strongest matched nonpersonalized baseline, require a point estimate of at least 10% less physical transfer with interval support, end-to-end p95 at most 105% of baseline, and both numerical equivalence and service constraints satisfied. Stop scaling history-based prefetch if the benefit appears only in hit rate or synthetic single-user settings.

## H9 version contract for streaming updates

From the same checkpoint and permitted data stream, compare joint updates in each window with role microbatches followed by gate calibration in each window. Use periodic batch updates at equal cumulative effective tokens to evaluate release frequency. Limit every arm to data that has already arrived. Each candidate records its parent version, cursor, permission, interface, and state hash. Assign a single writer to each slot. Inject role upgrades, department conflicts, and distribution shifts. Record per-window cross-domain quality, maximum forgetting, routing drift, cost to target, and fault recovery. Revalidate subordinate components when a department-shared layer changes and all dependencies when the base model changes. Validate in isolation, roll out progressively, and publish atomically. Roll back to the most recent eligible version when limits are breached.

Account separately for data, weights, gradients, synchronization, and checkpoint traffic. Report HBM, RAM, NVMe, link bytes, device time, FLOPs, energy, and wall-clock time separately. In heterogeneous trials, first qualify standalone expert jobs and synchronize shared parameter groups in designated windows. Qualify NPU and cross-node training for operators, numerics, networking, and recovery, with separate budgets. Report capacity gains separately from cumulative cost to matched quality.

# Dual Anchors and Added-Parameter Ledger

| Anchor | First-round scope | Questions in scope |
| --- | --- | --- |
| Evolution anchor | Qwen3-0.6B-Base for smoke tests. Qwen3-1.7B-Base for algorithm screening. | Verify gradient flow, hierarchical structure, and budget adjustments based on capability error. Capability isolation, replacement, and composition each require separate controls. |
| Physics anchor | Pre-screen released native MoEs with 14B-35B total parameters. Qualify candidate licenses, runtimes, expert weight share, RAM/SSD, and bandwidth. | Measure inference residency, weight offloading, and transfers on a fixed checkpoint. Evaluate cache contention under concurrent load at this same anchor. |

Lock the model and tokenizer revisions, configuration and weight hashes, injection-layer indices, precision, hardware, and runtime for the first round. Schedule 7B-scale evolution experiments for phase two. For the physics anchor, also record total experts per layer, active experts per token, expert weight bytes, and the portion that can actually be offloaded. Native MoE inference results apply to the tested snapshot and workloads. Algorithm results from the evolution anchor apply to the tested base model, architecture, and tasks.

## Added SwiGLU branches

Each injection layer has 2 department-shared branches, 6 role branches, and a bias-free 8-slot linear gate. Each added branch has width 128 and 3 bias-free matrices for gate, up, and down projections. Both official base models have 28 layers. Their native FFN intermediate widths are 3,072 and 6,144, respectively. Inject branches into 4 layers and retain the backbone FFNs.

- Added FFN parameters = 4 × (2 + 2 × 3) × 3 × hidden size × 128.
- Added gate parameters = 4 × 8 × hidden size.
- Added active FFN parameters per token = 4 × 2 × 3 × hidden size × 128, or 3,145,728 and 6,291,456 for the two base models. Account for the gate and backbone paths separately.

| Base model | Hidden size | Added FFN | Added gate | Total added parameters |
| --- | ---: | ---: | ---: | ---: |
| 0.6B | 1,024 | 12,582,912 | 32,768 | 12,615,680 |
| 1.7B | 2,048 | 25,165,824 | 65,536 | 25,231,360 |

The added BF16 FFN weights occupy 25,165,824 bytes (25.17 MB, 24 MiB) and 50,331,648 bytes (50.33 MB, 48 MiB), respectively. At the previous ledger's estimate of 16 bytes per trainable parameter (2 each for BF16 weights and gradients, 4 for FP32 master weights, and 8 for Adam's 2 moments), the total added parameters require an estimated 201.85 MB and 403.70 MB. Measure peak HBM at the actual precision and residency settings, including activations, KV, workspaces, buffers, and the allocator. Report memory, link bytes, and FLOPs separately.

[Official Qwen3-0.6B-Base configuration](https://huggingface.co/Qwen/Qwen3-0.6B-Base/raw/main/config.json) · [Official Qwen3-1.7B-Base configuration](https://huggingface.co/Qwen/Qwen3-1.7B-Base/raw/main/config.json)

# Inference Offloading, Caching, and Training Offloading

## Native MoE inference capacity

Compare fully resident experts with weight offloading on the same device and model snapshot. Hold weights, precision, kernels, realized gate paths, context and output limits, request arrivals, and decoding settings fixed. Repeat cold and warm runs. Record peak HBM, RAM/SSD, link bytes, exposed I/O, GPU·h, throughput, and TTFT/TPOT. Use consistent peak definitions and sampling, and report allocator reservations and physical device usage separately. Establish output and numerical equivalence before comparing resources.

For the capacity screen, both arms must complete the same preregistered workload. Require at least 10% lower peak HBM, at most a 25% increase in cumulative inference GPU·h, and p95 end-to-end latency at most 125% of the fully resident baseline. Record a resident-arm OOM as a capacity-feasibility observation. Compare efficiency in configurations both arms can complete. A lower occupancy peak supports a capacity claim for the measured configuration.

## Caching and concurrency

In cache comparisons, fix the expert demand sequence, shared weight pool, byte capacity, cold/warm starting conditions, prefetch budget, and external arrival stream. In the interleaving ablation, fix the per-request expert sequence and external arrival stream. Record resulting changes to global processing order and batches. Screen using CPU traces, then measure queueing, throughput, and the low-frequency request SLA in live runs. Evaluate experiments that change expert selection in the H-Pool quality comparisons.

- H_bytes = demand-read bytes served from cache ÷ all demand-read bytes.
- B_load = weight bytes actually loaded during the measurement window, including demand misses, prefetches, and reloads. Account for link and trigger separately.

Against the strongest comparable nonpersonalized baseline, the live screen targets at least 10% lower B_load and end-to-end p95 latency at most 105% of baseline, subject to preregistered throughput, low-frequency request SLA, and quality constraints. Register capacity and caching results separately. Report cache hit rate, transfer bytes, device time, and compute separately.

## H2 training offloading

Run H2 separately to compare full residency, weight-only offloading, and weight and optimizer offloading. Hold checkpoint, random seed, precision, sequence length, batch, sample and update order, training kernels, and recomputation policy fixed. Verify the forward pass, training loss, gradients, and one parameter update on the same batch. Preregister tolerances using noise measured across repeated fully resident runs. After a recovery drill, verify the data cursor, training state, and update integrity. When using a CPU optimizer, report its numerical differences and costs separately.

In the pilot, estimate the net capacity gain from offloadable bytes less buffers and workspaces. Record insufficient capacity headroom if the estimated reduction is below 20%. H2 acceptance requires at least 20% lower peak HBM, at most 25% more cumulative training GPU·h to reach matched quality, and satisfaction of the consistency criteria. The confirmatory macro-average accuracy difference must have an interval lower bound above −1 pp. Record forward and backward reloads, activation recomputation, CPU updates, peak main-memory and NVMe usage, and failure reruns. The earlier 56 GiB main-memory cap applies to its target hardware. Register the available cap before testing a new platform. See v4.3 pages 32, 55-57, and 65-66.

# H5 Lifecycle Cost at Matched Quality

H5 tests whether the combined design reduces lifecycle cost per verified successful task at equivalent service quality and safety. Track A may run a live-service comparison independently. Lifecycle claims for a given scope require actual operation of knowledge updates, inference, maintenance, and the training jobs relevant to that scope. H4 shadow replay supplies training trigger counts and attribution evidence.

| Arm | Change |
| --- | --- |
| L0 · Strong baseline | Same base model, vanilla RAG, and the same pool of tools and external resources. Use an update strategy selected in an independent pilot. |
| L1 · Temporal evidence | Add validity filtering, conflict verification, dependency invalidation, and knowledge updates to L0. |
| L2 · Service reuse | Add output reuse, preference for deterministic tools, and external model selection to L1. |
| L3 · Integrated validation | Add screened experts, error diagnosis, training admission, maintenance, and scheduling to L2. |

Use L3 versus L0 as the primary comparison of the full design. L1 and L2 help estimate the corresponding incremental contributions. Share initial capabilities and output artifacts, permissions, request and knowledge event streams, arrival order, testers, and service objectives across arms. Restrict each arm to information visible at the same time. Include repeat tasks, fact changes, tool and routing failures, new capability gaps, and cross-domain composition in the event stream. Freeze request volume, observation horizon, pricing, and quality thresholds first. Record actual external costs for open and closed model calls. Treat internal FLOPs for closed models as unknown.

Cost per successful task = total incremental cost attributed to the observation period ÷ number of independently verified successful tasks.

Account for training phases without double counting. C_mod = C_warmup + ΣC_expert + C_router + C_align + C_joint + C_replay + C_eval + C_retry. The system ledger also covers knowledge acquisition, embedding and indexing, storage, retrieval, serving inference, tools, verification, release and rollback, communication, maintenance, and associated failures. List historical pretraining costs for the common base separately. Aggregate using agreed prices and record time per device type before combining heterogeneous costs. Report GPU/NPU hours, CPU core-hours, energy, network bytes, wall-clock time, and measurable training FLOPs separately. If a credible conversion is unavailable, present the resource vector and defer the combined cost judgment.

Use the confirmatory primary criteria from v4.3 page 35. Simultaneous interval lower bounds for strict success and the worst legacy-domain difference must both exceed −2 pp, with no critical loss in timeliness or safety. The point estimate of total cost per success must fall by at least 15% and the adjusted interval upper bound for the cost difference must be below 0. Evaluate quality at the fixed-budget endpoint and record cumulative cost to matched quality separately. Right-censor runs that fail to reach the target within budget and retain their actual costs. Allocate 0 GPU·h to H5 in the first round and budget the live end-to-end comparison separately.

# First-Round Budget and Stage Entry Criteria

The 48 GPU·h first round is for engineering screening. Caps reflect actual device occupancy, including training, inference, calibration, recomputation, and evaluation that belong to each stage. Charge failure reruns, recovery, and the sealed final evaluation to the shared reserve. Attribute each entry once.

| Stage | Cap | Minimum deliverable |
| --- | ---: | --- |
| S0 · Pilot and qualification | 6 GPU·h | 0.6B smoke test, gradient flow, and difficulty checks. Measure throughput, estimate the cost of complete pairs, and document physics-anchor qualification. |
| S1 · H1c structure | 14 GPU·h | Compare 2 × 3 hierarchical routing with flat routing at matched width and activation count on 1.7B. Report paired seeds and cross-domain and legacy-domain metrics. |
| S2 · H3 feedback | 8 GPU·h | Compare fixed proportions, loss-based sampling, and closed-loop capability-error feedback at equal budgets. Record the weakest capability and legacy-domain performance. |
| S3 · H4 shadow replay | 3 GPU·h | Evaluate time consistency, false training triggers, and genuine-gap recall on a controlled knowledge event stream. |
| S4 · Native MoE | 10 GPU·h | Run the inference-capacity comparison and cache screen separately on the same snapshot. Record each against its own criteria. |
| Recovery, reruns, and final evaluation | 7 GPU·h | Cover failures and repeats. Keep the per-run ledger and the planned final evaluation. |
| Total | **48 GPU·h** | Deliver raw data, run configurations, and reasons for incomplete work for each stage. |

In S0, check parameter counts, cache traces, and the data contract on CPU before measuring throughput for training, prefill, decoding, loading, and evaluation. Before each stage, lock 2 paired seeds or the applicable replication unit, minimum effective tokens, batch size, evaluation and warm-up sizes, minimum repeats per arm, and stopping rules. S1 and S2 also require pilot evidence of task learnability and reliable scoring. S4 requires a qualified native checkpoint and offloading setup. If projections exceed the cap, scale down the entire group under a common preregistered rule or defer it. Retain failure, missingness, and right-censoring records at the cap. Budget confirmatory power analysis, additional paired seeds, and sealed evaluation separately.

H6a/b and H7 commit to CPU and trace screening in the first round. H8 starts with a CPU ablation across 4 cells. Reserve complete S4 pairs for the capacity comparison and cache screen first. Charge bounded H8 live rechecks to the cache allocation. If H6a/b or H7 needs live inference with a changed route, run it after both primary comparisons finish and only if the S4 remainder covers every preregistered arm. Budget H2, H9, H5, and confirmatory experiments separately. Attribute CPU, storage, and retrieval costs to their respective stages.

In v4.4, the 48 GPU·h included 6 for the pilot, 14 for H-Mod, 6 for H-Pool, 10 for native inference, and a reserve of 12 that included H-Life. v4.5 assigns the 14 from H-Mod to H1c and reallocates 6 from H-Pool and 5 from H-Life to H3 (8) and H4 (3). Native inference keeps 10, and recovery and final evaluation reserve 7. First-round H-Life GPU allocation is zero. See v4.4 page 6.

# Reproducibility, Statistics, and Release Controls

### Required records for each run

| Category | Minimum record |
| --- | --- |
| Run | Run ID, hypothesis and arm, pairing ID, seed, code commit, model and tokenizer revisions, precision, runtime, hardware, routing configuration, and tensors eligible for updates. |
| Data and evaluation | Data snapshot and hash, license and permissions, task template or event cluster, split purpose, fact-validity time t and visibility time a, arrival order, evaluation rules and sealed-set hash, and independent verification results. |
| Execution and costs | Checkpoint and parent version, training window and data cursor, update steps and effective tokens, probe and replay spend, failure reasons, physical link bytes, device time, and waiting time. |
| Changes and recovery | Dependency snapshots, data withdrawal or quarantine status, version approval, staged rollout results, rollback target, and recovery time. Charge reruns to the original experiment budget. |

### From screening to confirmation

Freeze the primary comparisons, task strata, quality endpoints, practical thresholds, resource caps, and required runs before the first round. With 2 paired seeds, report direction, consistency, per-seed outcomes, and per-task outcomes. Use paired event clusters for replay with fixed versions and independent arrival streams or user clusters for caching. Use the pilot set for tuning and choosing among designs. After formal evaluation, retain failed arms and all preregistered results.

Use a new sealed set for confirmation. Determine seeds and sample sizes through power analysis based on paired-seed variance, same-item disagreement, and template-cluster correlation from the pilot. Preserve seed and template pairing within the hierarchy and use preregistered simultaneous intervals for multiple primary comparisons. A point estimate ≥3 pp with an interval lower bound >0 supports a positive effect and a practically relevant point estimate. Claim a true gain of at least 3 pp only when the interval lower bound also reaches 3 pp. For cost curves cut off by budget or by failure to reach the prespecified quality target, record right censoring and actual cumulative usage.

### Release and withdrawal

Training jobs write candidate snapshots only. Stage releases after passing independent regression, authorization, and dependency checks. Propagate data withdrawals to dependent outputs, evidence, caches, and model candidates. Exclude withdrawn or quarantined versions from rollback targets. Evaluate whether to retain affected weights, retrain them, or apply verified unlearning in a separate review. Record permission violations, future-evidence leakage, failures of numerical equivalence, and rollback failures as hard failures.

# External Evidence I · Modular Training and Routing

The following results come from the models, data, and budgets of the original papers. Each HS-MoE arm must meet its own quality and cost criteria. v4.3 lists BAR, EMO, and PureLoRA+ as [M08], [M18], and [M16]. BAR was first submitted in April 2026. This report uses its October revision. EMO was first submitted in May.

## BAR · Selective unfreezing and staged training

**Evidence.** BAR trains domain experts from the same base model, averages the diverged shared layers when merging, and then trains lightweight token routing. With hard freezing, the reward curve for mathematical reinforcement learning was nearly flat. In the experiment with newly added tool-call tokens, unfreezing the embeddings and language-model output layer increased the tool score from 20.3 to 46.4. The 7B-scale implementation reached an aggregate score of 49.1, compared with 47.8 and 50.5 for two retraining baselines. The comparison depends on whether retraining includes mid-training. With 4 of 5 experts active, the overall score was close to the full model's. Further reductions noticeably degraded math and code performance. [BAR v2, §§3.3, 5.1, and 5.3](https://arxiv.org/html/2604.18473v2)

**HS-MoE comparison.** Within the staged procedure, compare hard freezing with prespecified selective unfreezing. Fix data visibility, effective tokens, and calibration cost. Record which parameters each branch updates, shared-layer merge cost, legacy-domain regressions, and cost to matched quality. Control the set of trainable parameters separately in the comparison of staged and joint training.

## EMO · Document-level candidate pools

**Evidence.** During pretraining, EMO uses document boundaries to constrain tokens from the same document to choose from a common candidate pool. In the 14B-total, approximately 1B-active model trained on 1T tokens, retaining 25% or 12.5% of the experts reduced accuracy by about 1 or 3 pp, respectively. Adding the document constraint to an already pretrained standard MoE for 50B more tokens still underperformed EMO trained with the constraint throughout on most tests. [EMO v2, §§3.2 and 5.2 and Appendix B.4](https://arxiv.org/html/2605.06663v2)

**HS-MoE comparison.** Compare full, randomly restricted, and document-restricted pools with matching restricted sizes, model, data, and training budget. Pool-policy replay at a fixed checkpoint evaluates choices at inference time. Test the value of department priors, small-base adapters, and unseen cross-domain compositions in their respective experiments.

## PureLoRA+ · Whitened prototypes and router scale calibration

**Evidence.** This multimodal continual instruction-tuning method includes expert checkpoint selection, whitened prototype matching, and router scale calibration. At the same LoRA parameter budget, the independent method led on UCIT and TriGap. In the 3-round FLEX comparison, the joint approach scored 60.926 and the independent approach scored 57.903. PureLoRA+ with all components scored 59.80 on FLEX, 1.90 points higher than 3-round PureLoRA. [PureLoRA+ v1, §§4.1, 5, and 6.2-6.3](https://arxiv.org/html/2612.00077v1)

**HS-MoE comparison.** Fix the expert snapshots, available data, and candidate set. Fit whitening statistics and router scales on an independent calibration set. Compare ordinary cosine matching, whitened matching, and whitened matching with scale calibration on the sealed test set. Report the weakest domain, composition tasks, calibration cost, and shared-parameter changes. If comparing checkpoint selection, lock the number of eligible checkpoints, validation data, and selection rule in advance.

# External Evidence II · Inference Residency and Temporal Evidence

## MaskCoFT · Masked co-adaptive fine-tuning

**Evidence.** On Mixtral-8×7B and DeepSeek-V2-Lite, MaskCoFT learns a concentrated candidate set per layer, then fixes the sets and co-adapts routers and experts. Soft priors reorder candidates at inference while the full expert pool stays eligible. In a trace simulation with the stated LFU cache, expert reads per token fell by 23.7% and 10.1% respectively. In actual offloading runs, time per output token fell by up to 16.4% and 5.5%. Mean scores across 9 tasks were 1.22 and 0.46 pp lower than after unmasked cross-entropy fine-tuning. DeepSeek-V2-Lite's MMLU was 2.17 pp below its original base. [MaskCoFT v2, §§3.2 and 4.1-4.4](https://arxiv.org/html/2609.34077v2)

**HS-MoE comparison.** Match trainable parameters, training objective, and effective tokens across unmasked fine-tuning, masked co-adaptation, and soft reordering at inference. Evaluate per domain and report expert read counts, bytes actually loaded, and end-to-end latency separately. The paper's offline fine-tuning uses GPU data parallelism. Evaluate training-state offloading separately through equivalence in backpropagation and parameter updates.

## Bevy · Interleaving concurrent requests

**Evidence.** Bevy runs ready requests first to reveal their actual expert demand in later layers. The paper tested concurrency from 2 to 16. At 30% cache, predictive prefetch was faster than the no-prefetch baseline in nearly every configuration. In the specified experiment combining Bevy with prefetch, throughput fell by 4.2% and 5.4% at concurrency 2 and 4, respectively, and was roughly equal from 8 onward. In a breakdown using the same LFU cache, the expert read count was close to the no-prefetch baseline. Most of the benefit came from overlapping compute and transfers. The main throughput measurement excluded cache warm-up and steps with observed SSD slowdown. [Bevy v1, §§5.1-5.3 and 5.5](https://arxiv.org/html/2611.04794v1)

**HS-MoE comparison.** Hold routes, arrivals, cache capacity, and bandwidth fixed. Vary concurrent interleaving and authorized history independently and keep strong nonpersonalized baselines. Shuffle user identities as a negative control to check whether gains depend on matching users to their history. On the same native MoE anchor, report actual bytes loaded, throughput, end-to-end p95 including cold starts, and the low-frequency request SLA.

## Stale-Document Poisoning · Outdated retrieval evidence

**Evidence.** On 317 verified fact changes, stale evidence could flip otherwise correct answers. The 17%-91% range is the conditional flip rate across the tested models and domains among items answered correctly without retrieval. Reliable validity periods helped distinguish current evidence. Incorrect dates could have the opposite effect. v4.3 cites this study as [R18]. [Stale-Document Poisoning v1, §§3.5 and 5](https://arxiv.org/html/2609.31342v1)

**HS-MoE comparison.** Fix the corpus and retrieval budget. Compare vanilla RAG, single-time filtering, and dual-time TKE on the same request stream. Report time-consistent accuracy, conflict handling, and false training triggers per thousand requests by condition, including reliable, missing, and incorrect validity periods and explicit invalidation notices. Record fact-validity time and the evidence visibility cutoff separately. Estimate the false training trigger rate through the project's shadow replay.

# Deliverables and Follow-Up Decisions

### First-round deliverables

| Deliverable | Condition for the next stage |
| --- | --- |
| Parameter, zero-down-projection, and routing checks | Both evolution bases have traceable ledgers. Pilot tasks have a difficulty range in which learning is measurable. After forced warm-up, slot coverage, critical gradients, and routing health metrics can be verified. |
| Paired H1c and H3 results | Report each arm and seed, whether quality targets were reached, and weakest-domain and legacy-domain outcomes within equal budgets. Advance mechanisms with stable, qualifying screening signals to preregistered confirmation. |
| H4 shadow replay | Dual-time, evidence, and authorization checks are reproducible. Report diagnosis, accuracy, and candidate false triggers by failure type. Specify the counterfactual used to estimate savings from replay. |
| Physical capacity and caching | On the same authorized snapshot, deliver capacity and numerical-equivalence results separately from cache bytes and service metrics. Retain results for fully resident OOMs, the low-frequency request SLA, cold starts, and tail latency. |
| H7/H8 traces and component decisions | Report each low-cost control, budget, and missing evidence. State the scope when gains are limited to synthetic single-user runs or a particular baseline. |

### Dependencies for follow-up work

If H1c shows no hierarchical benefit, freeze expansion of the organizational layer and retain the flat control as an available H3 anchor. If individual experts improve but composition fails, check interface compatibility and legacy-domain regressions before testing limited joint calibration. If H3 only increases triggers or worsens forgetting, revert to a validated simple allocation policy. Add a learned H7 coordinator only after quantifying a bottleneck of the best simple method.

Formal H2 measures training capacity and cost at matched quality. H9 rechecks update order and drift windows under the same update permissions. Scaling to 7B, using real tasks, introducing heterogeneous devices, and running end-to-end H-Life each require comparable configurations and an independent budget. System components that have passed can continue validation independently.

### Interpreting results

Include the checkpoint, hardware, workload, quality target, and reproducibility conditions for every result. Retain positive and negative findings, outcomes unresolved because the budget ended, and capacity findings where the baseline cannot run the same workload. Establish claims across anchors, devices, or tasks with new controlled comparisons.
