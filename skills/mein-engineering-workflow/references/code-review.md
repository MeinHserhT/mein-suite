When to read: Reviewing a pull request or branch diff, or responding to code review feedback.

# 2-Axis Code Review & Receiving Feedback

## Contents
- [1. Pin the Diff & Trace Callers](#1-pin-the-diff--trace-callers)
- [2. Axis 1: Spec & Correctness](#2-axis-1-spec--correctness)
- [3. Axis 2: Standards & Over-Engineering](#3-axis-2-standards--over-engineering)
- [4. Finding Format & Verdict](#4-finding-format--verdict)
- [5. Receiving Review](#5-receiving-review)

## 1. Pin the Diff & Trace Callers

- Pin the full change with `git diff --merge-base <base>` plus any untracked files, and check diff paths against declared scope for scope creep.
- Look past the diff: whenever a signature, return shape, config key, or behavior changes, grep every caller and consumer.
- **Blast-radius triage:** Read trunk/core paths (entrypoints, auth, persistence, network, shared infra) deeply and skim isolated leaf UI; answer three pre-approval questions—*(1) which invariant UX must not change, (2) worst-case failure, (3) clean rollback?*

## 2. Axis 1: Spec & Correctness

Report Axis 1 separately from Axis 2 so style feedback never pollutes correctness findings:
- **Spec compliance:** Flag missing, partial, or wrong requirements and scope creep; quote the spec line (or state that no spec exists).
- **Priority order:** `Bug → Risk → Scale → Missing test → Speed`.
- **No case, no finding:** Name the exact input or state that triggers the defect, probe just below and above every limit, and state assumed load for scale notes.

## 3. Axis 2: Standards & Over-Engineering

- Check repo conventions and label code smells explicitly as heuristics (`"possible Feature Envy"`).
- Flag dead flexibility, speculative abstractions, and concrete delete/reuse/merge/split wins.
- Skip style, lint, or type issues that repo tooling already enforces.

## 4. Finding Format & Verdict

- **Format:** **Title** (`path:Lstart-end`) → what it is → problem → concrete fix → impact if skipped.
- **Groupings:** `Must fix` / `Should fix` / `Nice to have`.
- **Close with:** `Verdict:` (ship, or fix N first), `Lean: -N lines possible`, and `Not checked:` (unverified paths/conditions). Zero findings is a valid result—never invent one.

## 5. Receiving Review

- Verify each comment against the actual codebase and clarify unclear items before editing.
- Fix one verified item at a time with its covering test.
- Push back with technical reasons when feedback is wrong or out of scope; skip performative agreement.
