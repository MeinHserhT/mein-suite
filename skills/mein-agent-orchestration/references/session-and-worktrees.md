When to read: Long-session context pressure, phase-boundary transitions, cross-session handoffs (Part A), or Git worktree isolation for parallel code edits (Part B).

# Session Context, Handoffs & Worktrees

## Contents
- [Part A: Context, Phase Boundaries & Handoffs](#part-a-context-phase-boundaries--handoffs)
  - [1. Loading Order & Budget](#1-loading-order--budget)
  - [2. Cut Early, Protect Late](#2-cut-early-protect-late)
  - [3. Phase-Boundary Decision Tree](#3-phase-boundary-decision-tree)
  - [4. Restartable Handoff Contract](#4-restartable-handoff-contract)
- [Part B: Git Worktree Isolation](#part-b-git-worktree-isolation)
  - [5. Detect → Native Tool → Git Fallback](#5-detect--native-tool--git-fallback)

## Part A: Context, Phase Boundaries & Handoffs

### 1. Loading Order & Budget

- **Most persistent first:** Rules → Spec slice → target files + tests + 1 pattern + types → live error → chat history. Keep stable rules first, active task/error last.
- **Relative budget:** Load only task-relevant files; avoid starting complex multi-file edits in the last ~20% of the context window.

### 2. Cut Early, Protect Late

- **Drop noise first:** Compress failed attempts, verbose outputs, resolved discussion, and superseded drafts to 1-line conclusions; protect task definition, live error, active file, and hard constraints.
- **Honest usage:** Use the harness's native context meter when available; otherwise gauge qualitatively (turns, large outputs, recall drift)—never fabricate token counts from disk scans.

### 3. Phase-Boundary Decision Tree

Never compact mid-implementation. Evaluate top-down only when a phase finishes—first **yes** wins:
1. **Continue:** Next phase needs verbatim reasoning (e.g., grilling → build) and headroom remains.
2. **Reset / new session:** Clear or open a fresh thread if prior exploration is disposable (one-way—keep needed *why*).
3. **Handoff:** Switching harnesses, moving repos, handing off to a teammate, or forking a side task.
4. **Subagent:** Next task is tightly scoped and runs asynchronously (review or research).
5. **Compact / summarize:** Compact with a focus prompt (or seed a fresh session from a summary) otherwise; persist plan and state to disk first.

### 4. Restartable Handoff Contract

- **Location:** Save to OS temp dir (`$TMPDIR` / `/tmp` on Unix, `%TEMP%` on Windows—never inside the tracked workspace).
- **Header:** Date/time + reminder to re-verify live state (`git status`, branches, PRs).
- **Fields:** Accepted scope/decisions; done vs. pending tasks; working (with evidence) vs. failed approaches; verification commands/outcomes; risks/approvals; suggested skills; artifact paths/URLs (reference only).
- **Safety:** Redact secrets and PII; never infer human approval unless recorded in a durable artifact.

## Part B: Git Worktree Isolation

### 5. Detect → Native Tool → Git Fallback

Use worktrees for parallel code edits or isolated workspaces (defer single-branch policy to `mein-engineering-workflow`):
1. **Detect:** Compare `git rev-parse --git-dir` vs. `--git-common-dir` and check `git rev-parse --show-superproject-working-tree` (submodules != worktrees). Stay if already in a linked worktree.
2. **Native tool first:** Use the harness's built-in worktree or isolated workspace when present; verify `HEAD` includes unpushed commits (`START_HEAD`).
3. **Git fallback:** Default to `.worktrees/<branch>` (or `.worktrees`/`worktrees`); verify `git check-ignore -q .worktrees/` first (add to `.gitignore` and commit if unignored). Install deps, run baseline tests, and report failures before coding.
