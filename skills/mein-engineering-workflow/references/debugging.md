When to read: Root cause is unclear, crosses async/network/layer boundaries, is flaky, risks security/data-loss/money, or the fast-path fix failed.

# Systematic Debugging Protocol

## Contents
- [1. Deterministic Red Loop](#1-deterministic-red-loop)
- [2. Trace & Isolate Root Cause](#2-trace--isolate-root-cause)
- [3. Falsifiable Hypotheses & Probes](#3-falsifiable-hypotheses--probes)
- [4. Guard, Fix & Verify](#4-guard-fix--verify)
- [5. Three-Fix Stop](#5-three-fix-stop)

## 1. Deterministic Red Loop

- **Red command first:** Get one fast, deterministic command failing on the exact symptom before hypothesizing (test → CLI/curl → headless browser → `git bisect run`).
- **Stabilize flakes:** Raise reproduction rate first (seeds, stress loops, controlled timing) before patching.

## 2. Trace & Isolate Root Cause

- **Read full signal:** Inspect complete stack traces, logs, and recent diffs (`git log`/`git diff`), not just line 1.
- **Log boundaries once:** In multi-layer or async paths, log inputs/outputs at each boundary once to find *where* state diverges.
- **Diff working code:** Trace backward to the trigger and compare against a similar working path.

## 3. Falsifiable Hypotheses & Probes

- **Rank 3–5 hypotheses:** Write falsifiable claims (`"X causes Y because Z"`) ranked by likelihood before testing any.
- **One variable per probe:** Change or measure one factor per run to cleanly confirm or rule out a hypothesis.
- **Tag probes:** Prefix temporary logs `[DEBUG-xxxx]` for complete greppable cleanup.

## 4. Guard, Fix & Verify

- **Regression test first:** Write it at a seam reproducing the real call path and watch it fail.
- **Fix at source:** Grep every caller and fix once at the shared root cause instead of symptom-patching.
- **Conditional revert proof:** If a high-risk regression test was written *after* the fix or could pass vacuously, revert the fix (must fail) and restore; skip when pre-fix RED already proved it.
- **Clean exit:** Re-run exact repro + relevant suite, and confirm zero `[DEBUG-xxxx]` tags remain.

## 5. Three-Fix Stop

- After three failed fixes, stop patching and question the architecture or assumptions with the user.
