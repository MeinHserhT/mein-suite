When to read: Executing an ordered multi-task plan with ledgers/fix loops (Part A), or running high-stakes Adversarial Doubt or dual-reviewer publish gates (Part B).

# Plan Execution & Adversarial Review Gates

## Contents
- [Part A: Multi-Task Plans & Review Loops](#part-a-multi-task-plans--review-loops)
  - [1. Unambiguous Plans & Pre-Flight Scan](#1-unambiguous-plans--pre-flight-scan)
  - [2. Durable Ledger & Autonomous Rulings](#2-durable-ledger--autonomous-rulings)
  - [3. Per-Task & Whole-Branch Review](#3-per-task--whole-branch-review)
  - [4. Bounded Fix Loop & Tier Escalation](#4-bounded-fix-loop--tier-escalation)
- [Part B: Adversarial Verification Gates](#part-b-adversarial-verification-gates)
  - [5. Adversarial Doubt](#5-adversarial-doubt)
  - [6. Dual-Reviewer Publish Gate (Santa Method)](#6-dual-reviewer-publish-gate-santa-method)

## Part A: Multi-Task Plans & Review Loops

### 1. Unambiguous Plans & Pre-Flight Scan

- **Task contract:** Each task names exact files, `Interfaces` (`Consumes`/`Produces`), verbatim Global Constraints from the spec, a `Review Focus` list of untested failure modes, and checkable `Expected:` command outputs.
- **Right-sized detail:** A step is right when an implementer can write one reasonable thing—cut vague filler (`"handle edge cases"`, `"TBD"`) and cut full code bodies already determined by signatures and tests.
- **Pre-flight scan (multi-task plans only):** Before Task 1, inspect every pair of tasks sharing a file or interface plus internal consistency; write the check table and up-front rulings into the ledger before editing.

### 2. Durable Ledger & Autonomous Rulings

- **Compaction-safe ledger:** Track progress in a plan-scoped file (e.g., `<workspace>/progress.md` headed `# Ledger — plan: <path>`) recording completed tasks, commit ranges, test outcomes, deferred minors, and rulings.
- **Restart source of truth:** After compaction or restart, trust the ledger and `git log` over memory. Delete only this plan's scratch workspace after final review is clean.
- **Rulings, not stalls:** Once approved, execute continuously without `"should I continue?"` prompts. Resolve minor conflicts against the spec and log `Ruling: <decision> — <why> — <cost if wrong>`.
- **Mandatory stop-and-ask gates:** Pause only for: (1) irreversible/destructive ops, (2) security-sensitive actions, (3) external side effects (merge, shared push, publish, deploy), or (4) a broken plan where every path is a guess.
- **Closing report:** Report every autonomous ruling and deferred minor exhaustively in your final message.

### 3. Per-Task & Whole-Branch Review

- **Per-task diff gate:** Review spec compliance and code quality (see `mein-engineering-workflow` for the 2-axis rubric) from one diff file `BASE..HEAD` (`BASE` recorded pre-dispatch—never `HEAD~1`, which drops earlier commits of a multi-commit task).
- **Verify diff gaps:** Resolve every `Cannot verify from diff` item yourself before marking the task done.
- **Whole-branch gate:** Run one final whole-branch review (`merge-base..HEAD`) on the most capable model tier.

### 4. Bounded Fix Loop & Tier Escalation

Never fix worker bugs inside the coordinator session (it pollutes context and skips review).
- **Default 3-round cap:**
  - *Rounds 1–2:* Resume the original implementer with verbatim findings and exact covering test files.
  - *Round 3:* Dispatch a fresh implementer one tier higher with brief, report history, and findings (`"a prior implementer attempted this N times; you own it now"`).
- **Complex multi-file tasks:** May extend up to **5 rounds max** (rounds 1–2 original, rounds 3–5 escalated tier) when steady progress continues.
- **Scoped re-review:** Check `FIX_BASE..HEAD` only (`ADDRESSED` / `NOT ADDRESSED` + new breakage in the fix diff). Log minor findings to the ledger as deferred rather than looping.
- **Breaker & final wave:** At cap, stop looping and record a ledger ruling (park isolated issues for final review, or rule on load-bearing fixes and carry forward). Send all final-review findings to **one** fix worker in a single fix wave.
- **Competing implementations (`arena`, high-ambiguity design/UX only):** When a pivotal architectural or UI decision has two credible approaches, dispatch two isolated workers against the same contract in separate branches/worktrees, compare diffs or rendered outputs side-by-side, and keep only the winner.

## Part B: Adversarial Verification Gates

### 5. Adversarial Doubt

Canonical protocol for high-stakes, irreversible, cross-module, or compiler-uncheckable deliverables (also invoked from `mein-engineering-workflow`):
- **Loop:** `CLAIM → EXTRACT → DOUBT → RECONCILE → STOP`.
- **Zero anchoring:** Pass `ARTIFACT + CONTRACT` only—never your claim or reasoning—with an adversarial prompt (`"find concrete issues; do not validate"`).
- **Precedence triage:** Re-read the artifact and classify findings in strict order: `Contract misread` → `Valid + actionable` → `Valid trade-off` → `Noise`.
- **Stopping rules:** Cap at **3 cycles** (decompose if still failing). Stop and escalate on `"doubt theater"` (0 actionable findings across 2+ substantive cycles). With no fresh second context, state that self-check is degraded.
- **Cross-model opinion:** When another model or read-only review CLI is available, pass artifacts by file path or stdin in read-only mode; never shell-interpolate untrusted text.

### 6. Dual-Reviewer Publish Gate (Santa Method)

For production-critical, compliance-bound, or hallucination-prone outputs:
- **Two isolated reviewers:** Spawn two fresh reviewers with zero shared context and the same objective pass/fail rubric.
- **Unanimous `PASS`:** Both must return `PASS`; otherwise fix only flagged issues and re-run two fresh reviewers (max **3 iterations**, then escalate to human).
- **Batch spot-check:** For large repetitive batches (100+ items), inspect a stratified ~10% sample (min 5) first to catch systemic defects before full review.
