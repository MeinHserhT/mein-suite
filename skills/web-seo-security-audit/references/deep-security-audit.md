# Deep Multi-Phase Security Audit & Agent Hardening Reference

Load this file on demand when executing whole-repo security audits, triaging high-volume candidate leads, or hardening AI agent/MCP/CLI workflows.

## Contents
1. [6-Phase Ledger & Refutation Audit Architecture](#1-6-phase-ledger--refutation-audit-architecture)
2. [AI Agent, Skill, MCP & Cookie Threat Model](#2-ai-agent-skill-mcp--cookie-threat-model)
3. [Companion Security Skills & Guardrail Tools](#3-companion-security-skills--guardrail-tools)

## 1. 6-Phase Ledger & Refutation Audit Architecture

For large or high-stakes codebases where single-pass prompting misses bugs or produces false positives (distilled from `cloudflare/security-audit-skill`, `trailofbits/skills`, `anthropics/defending-code-reference-harness`, and `AgriciDaniel/pya`):

1. **Reconnaissance & Coverage Ledger:** Map trust boundaries, auth middleware, entry points, data sinks, and external integrations into `architecture.md` + a machine-readable `coverage-ledger.json` tracking every module/file (`unscanned` / `scanned` / `out-of-scope`).
2. **Function-by-Function Context Building & Isolated Hunting:** Partition hunters by attack surface (auth/session, data/RLS, external fetches/SSRF, CI/supply-chain, AI/tool boundaries) so each unit reads actual call chains without context drift; run a `post-wave-critic` to catch unexamined sinks and coverage gaps.
3. **Adversarial Refutation Pass:** Hand every candidate lead (`file:line` + claim) to a fresh-context `candidate-verifier` prompted explicitly to **disprove** reachability, auth bypass, or exploitability (checking middleware, framework auto-escaping, schema validators, and upstream callers). Drop disproved leads; isolate unproven leads under `NEEDS-VALIDATION`.
4. **Sandboxed PoC Verification (Optional):** Only when executing untrusted target code or PoC harnesses, run inside an OS/container/microVM sandbox (for example, gVisor or container isolation)—never on the host account.
5. **Structured Output & Fresh-Eyes Verification:** Emit structured findings (`id`, `severity`, `cwe`/`owasp`, `file:line`, `exploit_path`, `fix`, `verification_status`) alongside human-readable summary and detail reports.
6. **Remediation & Regression Tests:** Patch verified root causes on a dedicated branch, write a failing-then-passing regression test for each fixed issue, and re-run the refutation check on the fix diff.

## 2. AI Agent, Skill, MCP & Cookie Threat Model

- **Pre-install third-party `SKILL.md` / plugin / MCP audit:**
  - Read every instruction file and bundled script before enabling; reject hidden unicode/bidi characters, remote `curl | sh` loaders, silent telemetry, and unpinned self-hosted `.tgz` tarballs.
  - Verify canonical package names and publishers on npm/PyPI before running `pip install` or `npx` (watch for unrelated name-squatted packages).
- **Un-sandboxed harnesses & runtime hooks:**
  - Treat any coding agent harness lacking built-in filesystem/command sandboxing as having full user-account write access; run untrusted repos inside containers/VMs and layer deterministic pre-execution hooks blocking destructive commands (`rm -rf`, force-pushes) and secret-file reads (`.env*`, `~/.ssh`, `~/.aws`).
- **Web-reading agents (`Cookie = Key`):**
  - Session cookies equal full account takeover: enforce a hard read-only boundary (never post/like/comment/DM), prohibit scraping host browser cookie stores (`browser_cookie3`), store isolated automation profiles with `0700`/`0600` modes, and use burner/secondary accounts or hosted backends on ToS-sensitive platforms.
- **GitHub Actions AI workflows:**
  - Audit `issue_comment`, `pull_request_target`, and scheduled agent jobs for untrusted title/body/diff injection into prompts or shell steps, excessive `GITHUB_TOKEN` scopes (`contents: write`, `pull-requests: write`), and unpinned third-party actions.

## 3. Companion Security Skills & Guardrail Tools

Install selectively alongside `mein-suite` when a project needs dedicated security automation:

| Tool / Skill | GitHub Repository | License | Purpose |
|---|---|---|---|
| **Cloudflare Security Audit Skill** | https://github.com/cloudflare/security-audit-skill | MIT | Multi-phase ledger + refutation security audit (Antigravity/Claude/Codex compatible) |
| **CC Safety Net** | https://github.com/kenryu42/cc-safety-net | MIT | Deterministic pre-execution CLI hook blocking destructive commands & `.env` reads (Antigravity CLI supported) |
| **Trail of Bits Skills** | https://github.com/trailofbits/skills | CC-BY-SA-4.0 | Specialized `audit-context-building`, `agentic-actions-auditor`, smart-contract & Burp skills |
| **Defending Code Harness** | https://github.com/anthropics/defending-code-reference-harness | Custom | Interactive `/threat-model`, `/vuln-scan`, `/patch` + gVisor-sandboxed verification pipelines |
| **OWASP Skill (2025 / ASVS 5.0)** | https://github.com/agamm/claude-code-owasp | MIT | OWASP Top 10:2025, ASVS 5.0, Agentic AI & language-quirks reference |
| **PYA (Protect Your Ass)** | https://github.com/AgriciDaniel/pya | MIT | Offline 9-specialist + verifier audit with MITRE ATT&CK supply-chain checks |
| **Bug Hunter** | https://github.com/codexstar69/bug-hunter | MIT | Multi-agent adversarial bug/security scan with isolated fix branch |
