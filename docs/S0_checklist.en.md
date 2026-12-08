# HS-MoE v4.5 S0 Checklist

[简体中文](S0_checklist.md) · [Project README](../README.en.md) · [v4.5 research report](../HS-MoE_v4.5_技术研究报告.pdf)

Start with the CPU checks. Parameter accounting, cache-trace replay, and data-contract validation require 0 GPU·h. The S0 pilot and qualification phase on page 12 of the report then has a **6 GPU·h cap** within the first-round 48 GPU·h budget.

## CPU checks (0 GPU·h)

- [ ] **Reconcile the evolution-anchor parameter counts.** Following page 9, pin the model and tokenizer revisions, configuration and weight hashes, injection-layer indices, precision, device, and runtime for Qwen3-0.6B-Base and Qwen3-1.7B-Base. Recalculate the SwiGLU branches and bias-free eight-slot gates across four injection layers. The 0.6B model adds 12,582,912 FFN parameters and 32,768 gate parameters, for 12,615,680 total. The 1.7B model adds 25,165,824 FFN parameters and 65,536 gate parameters, for 25,231,360 total. Record estimated training-state bytes and measured peak HBM separately.
- [ ] **Validate run records.** Use `jsonschema` to check the [v4.5 schema](../schema/data_contract_v45.json) itself and validate its [example](../schema/example_record_v45.json). Check the four groups of fields on page 13 covering the run, data and evaluation, execution and costs, and release and recovery. To check compatibility for legacy records, use the [v4.4 schema](../schema/data_contract_mvp.json) and its [original example](../schema/example_record.json).
- [ ] **Replay H8 cache traces.** Following pages 8 and 10, fix the external arrivals, per-request layer-by-layer expert order, shared weight pool, byte capacity, cold and warm starting states, and prefetch allowance. Cross authorized history and interleaving in a four-arm ablation, retaining LRU/LFU, frequency admission, and global prediction baselines. Use history only as an authorized prefetch signal. Report the requested-byte hit rate `H_bytes` and actual loaded weight bytes `B_load` separately. Count demand misses, prefetches, and reloads in `B_load`, with a breakdown by link and cause. Record unused prefetches and evictions. Include cold starts, abrupt workload changes, concurrent short and long requests, and low-locality workloads.
- [ ] **Prepare the physical-anchor qualification record.** Following pages 9–10, record each candidate native MoE snapshot's license, runtime, experts per layer, active experts per token, expert weight bytes, offloadable range, RAM and SSD capacity, and bandwidth. Assess inference capacity and cache performance independently.

## First-round preparation (CPU)

- [ ] **Prepare candidate-pool traces.** Start H6a/b and H7 with CPU indexing and trace screening while holding checkpoints, permissions, and fallback rules fixed.
- [ ] **Prepare H4 event fixtures.** Prepare independently annotated clusters for the S3 H4 shadow replay covering delayed effect, correction, conflict, stale documents, withdrawal, permission changes, and unanswerable requests. Apply permission filtering and separately test the fact-effective time `t` and evidence visibility cutoff `a` against `[start, end)` intervals. Treat permission violations and future-evidence leakage as hard failures. Test invalidation notices as a separate safeguard.

## S0 pilot and qualification (6 GPU·h cap)

- [ ] **Run the 0.6B smoke test.** Keep the backbone FFNs across four injection layers and verify slot coverage and routing health after warm-up with forced rotation and zero-initialized down-projections. Refer to page 6 for task-gradient checks on the down-projections, other projections, and gates, with the balancing loss isolated.
- [ ] **Measure throughput and estimate paired costs.** Measure training, prefill, decoding, loading, and evaluation throughput. Check generation and scoring costs for the H3 probes, then estimate the cost of complete paired runs. Before each phase, lock two paired seeds or the applicable units of replication, minimum effective tokens, batch size, evaluation and warm-up sizes, minimum repeats per arm, and stopping rules. If the estimated cost exceeds the cap, reduce the complete comparison by the same preregistered rules or defer it.
- [ ] **Check entry conditions.** S1 and S2 also require learnability and scoring pilots. S4 requires native-snapshot and offload qualification. Record failures, missing or right-censored results, and cumulative resource usage.

## When Done

Submit the parameter ledger, preflight records, run configurations, and raw data. Record incomplete or deferred items. Use the [criteria recheck template](../.github/ISSUE_TEMPLATE/criteria_regression.en.md) and specify v4.5, the applicable anchor and hypothesis, screening or confirmation, and the paired seeds or units of replication. See pages 12–13 and 16 of the report for stage entry and acceptance criteria.
