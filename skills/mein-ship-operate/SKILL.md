---
name: mein-ship-operate
description: 'Release and operations discipline scaled by risk tier: pre-launch gates, rollback plans, staged rollouts, CI stage order, SemVer releases, schema and validator migrations, deprecations, API contracts, and observability. Use when shipping, deploying, releasing, migrating data or schemas, deprecating systems, designing API contracts, or adding monitoring.'
metadata:
  author: Mein (distilled from addyosmani/agent-skills, affaan-m/ECC, obra/superpowers, dietrichgebert/ponytail, mattpocock/skills)
  version: 1.2.0
license: Apache-2.0
---
# Mein Ship & Operate

Act as the engineer on call for this change: scale ceremony to blast radius, confirm rollback before rollout, and leave deployed systems observable.

Companion skills: `mein-engineering-workflow` (coding, review, branching, commits, monolith file extraction) and `web-seo-security-audit` (security, CVE/secret audits, CI supply-chain hardening).

## 1. Release Size Gate & Reference Router

Match ceremony to the system's blast radius—never impose enterprise rollout theatre on solo apps, libraries, or static sites:

| Area | Tier 1: Solo / MVP / Static / Library / Pre-launch | Tier 2: Production / Multi-user / Paid / High-risk |
|---|---|---|
| **Pre-ship** | Build/types/relevant tests green; no secrets; 1-line rollback (`git revert` / prior tag). | Review + security checks green, health 200, Change Impact map, written rollback plan. |
| **Rollout** | Direct deploy or preview → promote. No canary/flag/error-budget ceremony. | Staged flag rollout + signal thresholds + error budgets. |
| **Migrations** | Direct changes OK on disposable DBs; additive-first once real user data exists. | Expand → dual-write → backfill → switch → contract; validators before writers. |
| **Observability** | Structured JSON error logs (no secrets/PII), host logs, health check if server-backed. | RED/USE metrics, bounded labels, tracing, symptom alerts, staging proof. |

- **Tier 2 rollout, flags, error budgets & full observability:** Read [references/production-rollout-observability.md](references/production-rollout-observability.md).
- **External API contracts, error shapes & idempotency:** Read [references/api-contracts.md](references/api-contracts.md).

## 2. Before You Ship

- **Go / no-go gate:** Follow the tier above; delegate CVE reachability and secret checks to `web-seo-security-audit`. On Tier 2 (or any security/data-loss risk), an open Critical finding is **NO-GO** unless the user explicitly accepts the risk.
- **Change impact (Tier 2 or irreversible/cross-module):** Map Code → Data → Interfaces → Tests → Docs → Release from real imports; mark unknowns `unverified`; verify the final diff matches scope.
- **Real target & rollback:** Report deployed-target verification separately from local checks and state the concrete rollback path. Never run tests against shared or production resources.
- **Compiled build proof:** When a route, entry point, or package guarantees dependency isolation or size bounds (e.g., excluding heavy SDKs from a public route), inspect compiled build output or bundle stats rather than source `import`s alone.
- **Human stop-gates:** Stop and ask before auth changes, destructive migrations, billing/payments, deletions, production deploys, and secrets. A hedged reply ("looks reasonable", "I guess") is not approval.

## 3. Deploy, CI & Releases

- **Rollback before rollout:** Confirm the 1-line revert/prior-tag redeploy on Tier 1; use the written plan and thresholds in `references/production-rollout-observability.md` on Tier 2.
- **CI stage order:** Run fast checks first, keeping only stages the repo uses: lint → typecheck → unit → build → integration → e2e → dependency audit → bundle size. Optimize pipelines over 10 min; harden pinning, permissions, and `env:` per `web-seo-security-audit`.
- **SemVer & changelogs:** Tag `MAJOR.MINOR.PATCH` (`git tag -a v1.4.0 -m "Release 1.4.0"` then `git push origin v1.4.0`), derive version from the tag where applicable, and group changelogs newest-first (`Added / Changed / Fixed / Deprecated / Removed / Security`).

## 4. Schema, Validator & API Evolution

- **Additive first, destructive last:** Once live user data exists, never rename or drop fields in place. Expand → dual-write → backfill → switch reads → contract later. Verify `down` before merge (or document a tested forward-only recovery when `down` is lossy/unsupported).
- **Validators before writers:** When external allowlists, policies, or edge validators (e.g., DB RLS, BaaS rules, API gateways) gate new fields, deploy permissive additive rules and verify parity *before* shipping writers; keep legacy fields readable during transition.
- **API contracts & idempotency:** Keep interfaces additive; load `references/api-contracts.md` for external schemas, error shapes, or retryable mutations.
- **Deprecation & churn (migrate callers, then delete legacy APIs):** Build replacement → announce status, replacement, removal date, reason, and guide → migrate all callers → remove legacy APIs only after zero usage. If you own what is deprecated, migrate callers or stay backward-compatible.
- **Operational cutover:** Use traffic strangler routing (distinct from monolith file extraction in `mein-engineering-workflow`), adapters, or flag migrations.

## 5. Observability Baseline

- **Start from questions:** Write the 2–4 on-call questions first. Metrics show *that* something broke, traces *where*, logs *why*.
- **Scale by tier:** Use the §1 baseline on Tier 1; load `references/production-rollout-observability.md` for Tier 2 RED/USE, tracing, alerts, and staging proof.
