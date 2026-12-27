When to read: Task exceeds Small tier (multi-file feature, >~30 min, unclear requirements, architectural change, or strict TDD).

# Planning, Slicing & Strict TDD

## Contents
- [1. Spec Interview & Assumptions](#1-spec-interview--assumptions)
- [2. Spec Lock](#2-spec-lock)
- [3. Vertical Slices & Monolith Extraction](#3-vertical-slices--monolith-extraction)
- [4. Strict TDD & Test Quality](#4-strict-tdd--test-quality)
- [5. Batch Queues & Reversible Transforms](#5-batch-queues--reversible-transforms)

## 1. Spec Interview & Assumptions

- **Ask only what changes the build:** Ask when neither the prompt nor repo answers it and the choice alters implementation.
- **Correctable assumptions:** For low-impact unknowns, state `ASSUMPTIONS: ... correct me now or I'll proceed` instead of blocking.
- **Batch rounds:** Put all currently answerable questions in one numbered round with a recommended default each; hold dependent questions for the next round.
- **Grill mode:** When asked to interview/grill, continue until no open architectural decision remains.

## 2. Spec Lock

Before coding non-trivial work, lock in writing:
- **Measurable acceptance criteria:** `scenario → action → expected → must not → how verified` (never vague "fast/secure/robust").
- **Boundaries & targets:** `Always` / `Ask first` / `Never`, exact target files, invariants, proving commands, and out-of-scope list (park mid-build ideas there).
- **Options:** Offer 2–3 real trade-offs with a recommendation for non-trivial design choices.

## 3. Vertical Slices & Monolith Extraction

- **Tracer-bullet slices:** Each slice crosses all required layers, is demoable alone, and fits one fresh context.
- **Split heuristic:** >5 files, >3 acceptance bullets, or `"and"` in the title usually signals a split.
- **Sequencing:** Name blockers, do prefactoring first, build highest-risk slice first, checkpoint every 2–3 slices. Wide mechanical refactors run `expand → migrate in batches → contract`.
- **Monolith strangler extraction:** When editing an oversized monolith (e.g., ~1,000–1,500+ lines), extract the touched vertical slice into a cohesive submodule instead of growing the monolith or rewriting wholesale.

## 4. Strict TDD & Test Quality

- **Loop (features & risky logic):** `RED → GREEN → REFACTOR`, strictly one test → one implementation → repeat (never all tests first). RED counts only when the test fails on the intended assertion, not syntax/setup.
- **Tests worth keeping:**
  - Assert public behavior, not private internals.
  - Expected values are independent literals—never recomputed using code-under-test logic.
  - Mock only system boundaries (network, external APIs, clock, randomness); never assert on mock internals.
  - Poll for real conditions instead of fixed `sleep`.

## 5. Batch Queues & Reversible Transforms

- **Centralize batch work:** Run batch fetches/enrichment in a state or service-layer queue rather than per-item UI hooks (avoids skipped off-screen items and `O(N^2)` persist storms).
- **Refresh invalidation:** Wire user-triggered refresh to explicit cache invalidation rather than silently serving stale data.
- **Preserve source data:** Store canonical source fields separately from derived/normalized/translated outputs so toggling or reprocessing never destroys original values.
