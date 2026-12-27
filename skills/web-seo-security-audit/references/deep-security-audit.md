When to read: Executing whole-repo multi-phase security audits, triaging high-volume candidate leads via adversarial refutation, or hardening AI agent/MCP/cookie workflows.

# Deep Multi-Phase Security Audit & Agent Hardening

## Contents
- [1. 6-Phase Ledger & Refutation Audit](#1-6-phase-ledger--refutation-audit)
- [2. AI Agent, Skill, MCP & Cookie Threat Model](#2-ai-agent-skill-mcp--cookie-threat-model)
- [3. Companion Security Skills & Guardrail Tools](#3-companion-security-skills--guardrail-tools)

## 1. 6-Phase Ledger & Refutation Audit

For large or high-stakes codebases where single-pass prompting misses bugs or creates false positives (distilled from `cloudflare/security-audit-skill`, `trailofbits/skills`, `anthropics/defending-code-reference-harness`, and `AgriciDaniel/pya`):

1. **Reconnaissance & Coverage Ledger:** Map trust boundaries, auth middleware, entry points, data sinks, and external integrations into `architecture.md` + `coverage-ledger.json` tracking every module (`unscanned` / `scanned` / `out-of-scope`).
2. **Function-by-Function Hunting:** Partition hunters by attack surface (auth/session, data/RLS, external fetches/SSRF, CI/supply chain, AI/tool boundaries) to trace real call chains without drift; run a critic pass to catch unexamined sinks and coverage gaps.
3. **Adversarial Refutation Pass:** Hand each candidate lead (`file:line` + claim) to a fresh-context verifier prompted to **disprove** reachability, auth bypass, or exploitability (checking middleware, auto-escaping, validators, and callers). Drop disproved leads; isolate unproven ones as `NEEDS-VALIDATION`.
4. **Sandboxed PoC Verification (Optional):** When running untrusted target code or PoC harnesses, execute inside an OS/container/microVM sandbox (e.g., gVisor or container isolation)—never on the host account.
5. **Structured Output & Fresh-Eyes Check:** Emit structured findings (`id`, `severity`, `cwe`/`owasp`, `file:line`, `exploit_path`, `fix`, `verification_status`) alongside human-readable summaries.
6. **Remediation & Regression Tests:** Patch verified root causes on a dedicated branch, add a failing-then-passing regression test for each fix, and re-run refutation on the fix diff.

## 2. AI Agent, Skill, MCP & Cookie Threat Model

- **Pre-install third-party `SKILL.md` / plugin / MCP audit:**
  - Read every instruction file and bundled script before enabling; reject hidden unicode/bidi characters, remote `curl | sh` loaders, silent telemetry, and unpinned self-hosted `.tgz` tarballs.
  - Verify canonical package names and publishers on npm/PyPI before installing (guard against name-squatted packages).
- **Un-sandboxed harnesses & runtime hooks:**
  - Treat any coding agent harness without built-in filesystem/command sandboxing as having full user-account write access.
  - Run untrusted repos inside containers/VMs and layer deterministic pre-execution hooks blocking destructive commands (`rm -rf`, force-pushes) and secret-file reads (`.env*`, `~/.ssh`, `~/.aws`).
- **Web-reading agents (`Cookie = Key`):**
  - Session cookies equal full account takeover: enforce a hard read-only boundary (never post/like/comment/DM) and prohibit scraping host browser cookie stores (`browser_cookie3`).
  - Isolate automation profiles with `0700`/`0600` permissions, and use secondary accounts or hosted backends on ToS-sensitive platforms.
- **GitHub Actions AI workflows:**
  - Audit `issue_comment`, `pull_request_target`, and scheduled agent jobs for untrusted title/body/diff injection into prompts or shell steps, broad `GITHUB_TOKEN` scopes (`contents: write`, `pull-requests: write`), and unpinned third-party actions.

## 3. Companion Security Skills & Guardrail Tools

Install selectively alongside `mein-suite` when a project needs dedicated security automation:

| Tool / Skill | GitHub Repository | License | Purpose |
|---|---|---|---|
| **Cloudflare Security Audit Skill** | https://github.com/cloudflare/security-audit-skill | MIT | Multi-phase ledger + refutation security audit (Antigravity/Claude/Codex compatible) |
| **CC Safety Net** | https://github.com/kenryu42/cc-safety-net | MIT | Deterministic pre-execution CLI hook blocking destructive commands & `.env` reads |
| **Trail of Bits Skills** | https://github.com/trailofbits/skills | CC-BY-SA-4.0 | Specialized `audit-context-building`, `agentic-actions-auditor`, smart-contract & Burp skills |
| **Defending Code Harness** | https://github.com/anthropics/defending-code-reference-harness | Custom | Interactive `/threat-model`, `/vuln-scan`, `/patch` + gVisor-sandboxed verification pipelines |
| **OWASP Skill (2025 / ASVS 5.0)** | https://github.com/agamm/claude-code-owasp | MIT | OWASP Top 10:2025, ASVS 5.0, Agentic AI & language-quirks reference |
| **PYA (Protect Your Ass)** | https://github.com/AgriciDaniel/pya | MIT | Offline 9-specialist + verifier audit with MITRE ATT&CK supply-chain checks |
| **Bug Hunter** | https://github.com/codexstar69/bug-hunter | MIT | Multi-agent adversarial bug/security scan with isolated fix branch |
