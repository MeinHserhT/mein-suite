# Upstream & Companion Sync Index

Live-verified GitHub repository ledger for tracking upstream updates, release tags, and commit deltas that inform `mein-suite`.

- **Last verified snapshot:** `2026-12-25`
- **Quick refresh via GitHub CLI (`gh`):**

```bash
gh api repos/<owner>/<repo> --jq '{stars:.stargazers_count, license:.license.spdx_id, pushed:.pushed_at}'
```

---

## 1. Core Upstreams Distilled in `v2.3.0` (Verified `2026-12-25`)

| Repository | Stars | License | Latest Tag | HEAD SHA | Last Push | Distilled Into / Role |
|---|---:|---|---|---|---|---|
| [RinDig/icm-architect](https://github.com/RinDig/icm-architect) | 15,398 | MIT | — | `8bc2f56` | 2026-10-24 | `mein-workspace-architect` (`L0–L4`, `CONTEXT.md`, `Restructure`, `Walk Test`), `mein-agent-orchestration`, `mein-skill-authoring` |
| [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | 14,591 | MIT | — | `d1b0e38` | 2026-12-25 | `mein-workspace-architect` (disk-backed slicing), `mein-agent-orchestration` (capability-gated scaffolding, proactive pruning, timeouts), `mein-skill-authoring`. *No local file sandbox — run inside VM/container for untrusted repos.* |
| [cursor/plugins](https://github.com/cursor/plugins) (`pstack/`) | 27,658 | MIT (`pstack`) | — | `3f7f415` | 2026-12-25 | `mein-engineering-workflow` (`Shift Left`, Poteto Pyramid, directory boundaries, *code is memory*, phase-gated constraints), `mein-agent-orchestration` (`arena`), `mein-ship-operate` (migrate-then-delete) |
| [michael-denyer/pstack-claude](https://github.com/michael-denyer/pstack-claude) | 5,849 | MIT | `v1.0.2` | `6c45794` | 2026-12-24 | Community port of `pstack` for Claude Code / Antigravity / Codex (companion reference) |
| [backnotprop/pstack](https://github.com/backnotprop/pstack) | 9,208 | MIT | — | `8b6f0a1` | 2026-12-24 | Alternate community port of `pstack` (companion reference) |
| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 90,143 | MIT | — | `ff8913c` | 2026-12-17 | `web-seo-security-audit` & `references/deep-security-audit.md` (6-phase coverage ledger + adversarial refutation) |
| [trailofbits/skills](https://github.com/trailofbits/skills) | 9,142 | CC-BY-SA-4.0 | — | `c8b8821` | 2026-12-23 | `web-seo-security-audit` `#40` & `references/deep-security-audit.md` (audit context building, AI-triggered GitHub Actions) |
| [anthropics/defending-code-reference-harness](https://github.com/anthropics/defending-code-reference-harness) | 8,105 | Custom | — | `d3bea6b` | 2026-08-06 | `web-seo-security-audit` `references/deep-security-audit.md` (threat-model / scan / patch with gVisor sandbox PoC) |
| [kenryu42/cc-safety-net](https://github.com/kenryu42/cc-safety-net) | 2,288 | MIT | `v2.11.1` | `b305f64` | 2026-12-25 | `mein-engineering-workflow` §5 & `web-seo-security-audit` `#35` (deterministic pre-execution safety hooks) |
| [INK-Q/agy-fast](https://github.com/INK-Q/agy-fast) | 6,320 | MIT | `v0.4.0` | `572a694` | 2026-12-24 | `mein-engineering-workflow` §2 (outline-first slicing), `mein-agent-orchestration` §2/§6 (read-only `--tools`, screenshot cache offloading), `mein-skill-authoring` (`agy plugin validate --strict`) |
| [earendil-works/pi](https://github.com/earendil-works/pi) | 129,576 | MIT | `v1.11.0` | `cd9c7cd` | 2026-12-25 | `mein-agent-orchestration` §2 (MCP deferred discovery & sandboxed code-mode batching), `web-seo-security-audit` `#35` (un-sandboxed harness VM/container guardrail) |
| [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) | 149,314 | Apache-2.0 | — | `4e7cb56` | 2026-12-24 | `mein-engineering-workflow` (`notary`, `scope-creep-detector`, `Open Capture`), `mein-agent-orchestration` (`shift-brief`), `mein-ship-operate` (3-lane PR triage), `mein-skill-authoring` (`Executor → Analyst → Mutator`) |
| [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) | 123,517 | MIT | `v1.6.3` | `af15a76` | 2026-12-24 | `mein-agent-orchestration` §3 (structured error-code branching), `web-seo-security-audit` `#35`/`#40` (`Cookie = Key`, PyPI name-squatting warning — never `pip install agent-reach`), `mein-skill-authoring` §7 (`install.md`, offline `doctor` vs. live `check`) |
| [EricTechPro/super-board](https://github.com/EricTechPro/super-board) | 990 | MIT | `v3.1.2` | `d0b7d5a` | 2026-10-29 | `mein-skill-authoring` §1 (`Not covered` explicit scope boundaries) & `rules/AGENTS.md` |
| [SnailSploit/Claude-Red](https://github.com/SnailSploit/Claude-Red) | 13,564 | MIT | `v0.3.0` | `6196ba7` | 2026-11-17 | `web-seo-security-audit` (written-ROE boundary only; offensive skills out of scope) & `mein-skill-authoring` §1 (cross-OS `openrsync` & Linux case-sensitivity packaging checks) |
| [21ar/open-ui](https://github.com/21ar/open-ui) | 4,397 | None | — | `9cb21bd` | 2026-12-24 | `mein-frontend-design` §2/§6 & `references/motion-and-registries.md` (`AI.md`/`DESIGN.md` trigger-anchor-settle craft). *No license — study mechanics only; use `--filter=blob:none --sparse` (`~5.4 GB` full clone).* |

---

## 2. Companion UI/Motion, Security & CI Repos (Verified `2026-12-25`)

| Repository | Stars | License | Latest Tag | HEAD SHA | Last Push | Companion Skill & Sync Notes |
|---|---:|---|---|---|---|---|
| [Jakubantalik/transitions.dev](https://github.com/Jakubantalik/transitions.dev) | 7,968 | Custom | — | `fbd2aee` | 2026-12-24 | `mein-frontend-design` — 0-dep CSS transitions (`prefers-reduced-motion`) |
| [Jakubantalik/Libraries.dev](https://github.com/Jakubantalik/Libraries.dev) | 5,640 | MIT | `voice-glow@0.2.0` | `3ea7a87` | 2026-12-24 | `mein-frontend-design` — AI UI micro-interaction packages |
| [legions-developer/evilcharts](https://github.com/legions-developer/evilcharts) | 3,357 | MIT | — | `4c2dd7c` | 2026-10-29 | `mein-frontend-design` — Animated `shadcn/ui` charts (Recharts/ECharts) |
| [starc007/ui-components](https://github.com/starc007/ui-components) (`beUI`) | 2,290 | MIT | `v0.2.0` | `11c8d54` | 2026-12-25 | `mein-frontend-design` — Web + React Native UI components + MCP/skill |
| [BoardUI/boardui](https://github.com/BoardUI/boardui) | 1,716 | MIT | — | `8190cb4` | 2026-12-15 | `mein-frontend-design` — React 19 / React Aria dashboard & Agentic UI blocks |
| [kuratlielia/uiarc](https://github.com/kuratlielia/uiarc) (`Arc UI`) | 1,653 | MIT | — | `834b35b` | 2026-12-24 | `mein-frontend-design` — TSX + CSS Modules dense visualizations + read-only MCP |
| [cabralorenzo/bencho](https://github.com/cabralorenzo/bencho) | 265 | Custom/MIT | — | `53e336c` | 2026-12-19 | `mein-frontend-design` — Interactive blocks + Web Audio UI sounds |
| [minh-kendo25/Fragma-UI](https://github.com/minh-kendo25/Fragma-UI) | 169 | MIT | — | `06ab2cd` | 2026-12-25 | `mein-frontend-design` — `Match`/`Vibe`/`Auto` handoff + local stdio MCP. *Clone repo locally; avoid unpinned self-hosted `.tgz`.* |
| [LottieFiles/dotlottie-web](https://github.com/LottieFiles/dotlottie-web) | 986 | MIT | `@lottiefiles/dotlottie-solid@0.8.5` | `032d33d` | 2026-12-24 | `mein-frontend-design` — Modern Rust+WASM `.lottie` runtime |
| [airbnb/lottie-web](https://github.com/airbnb/lottie-web) | 33,391 | MIT | — | `bede03d` | 2025-09-01 | `mein-frontend-design` — Classic JSON Lottie renderer |
| [codexstar69/bug-hunter](https://github.com/codexstar69/bug-hunter) | 639 | MIT | `v3.2.1` | `b412f98` | 2026-10-29 | `mein-engineering-workflow` / `web-seo-security-audit` — Adversarial multi-agent bug hunter |
| [agamm/claude-code-owasp](https://github.com/agamm/claude-code-owasp) | 538 | MIT | — | `1ae29cb` | 2026-11-03 | `web-seo-security-audit` — OWASP 2025 / ASVS 5.0 reference |
| [ghostsecurity/skills](https://github.com/ghostsecurity/skills) | 487 | Apache-2.0 | — | `25fdf06` | 2026-09-28 | `web-seo-security-audit` — Static code, dependency & secret scans |
| [tanviet12/vbsec](https://github.com/tanviet12/vbsec) | 386 | MIT | `v0.8.0` | `5fed550` | 2026-11-17 | `web-seo-security-audit` — Zero-dep vibe-coding vulnerability rules |
| [AgriciDaniel/pya](https://github.com/AgriciDaniel/pya) | 336 | MIT | `v2.0.0` | `416c17f` | 2026-10-23 | `web-seo-security-audit` — 9-specialist parallel audit + verifier |
| [AxoraSecurity/agentguard](https://github.com/AxoraSecurity/agentguard) | 27 | MIT | — | `547b794` | 2026-11-30 | `web-seo-security-audit` `#35` — Pre-install `SKILL.md`/MCP scan (successor to 404 `GoPlusSecurity/agentguard`; audit carefully before running) |
| [openai/codex-action](https://github.com/openai/codex-action) | 1,352 | Apache-2.0 | `v1.16` | `72a8252` | 2026-12-18 | `mein-ship-operate` §3 — Optional GitHub Action for independent PR review |
| [BurntSushi/ripgrep](https://github.com/BurntSushi/ripgrep) | 71,230 | Unlicense | `16.0.0` | `496a9db` | 2026-12-23 | `mein-engineering-workflow` / `mein-workspace-architect` — Fast disk-backed regex slicing (`rg`) |

---

## 3. Existing `v1.0–v2.2` Upstream Lineage (Delta Watch)

Previously distilled base collections tracked for ongoing deltas:

- [mattpocock/skills](https://github.com/mattpocock/skills) — `357,164★` (MIT, `v1.3.2`, `688f28b`, 2026-12-23)
- [pbakaus/impeccable](https://github.com/pbakaus/impeccable) — `130,742★` (Apache-2.0, `engine-v0.1.56`, `dfc1d23`, 2026-12-25)
- [obra/superpowers](https://github.com/obra/superpowers)
- [affaan-m/ECC](https://github.com/affaan-m/ECC)
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills)
- [dietrichgebert/ponytail](https://github.com/dietrichgebert/ponytail)
- [colbymchenry/codegraph](https://github.com/colbymchenry/codegraph)
- [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill)
- [miqdadbadjuber/anti-slop](https://github.com/miqdadbadjuber/anti-slop)
- [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)
- [google-gemini/demolab](https://github.com/google-gemini/demolab) (`gemini-frontend-design`)
- [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance)
