When to read: Executing a Tier 2 production/multi-user/high-risk rollout, managing feature flags or error budgets, or setting up production observability and alerts.

# Tier 2 Production Rollout & Observability

## Contents

- [1. Staged Rollout & Thresholds](#1-staged-rollout--thresholds)
- [2. Rollback Plan & First Hour](#2-rollback-plan--first-hour)
- [3. Feature Flags & Error Budgets](#3-feature-flags--error-budgets)
- [4. Production Observability & Alerts](#4-production-observability--alerts)

## 1. Staged Rollout & Thresholds

- **Merge is not launch:** Merging code behind a dark flag is milestone one; budget dedicated post-merge time for cleanup, audit, polish, and staged flag ramp before declaring launch.
- **Staged rollout behind a flag:** Staging (full suite + smoke test) → prod flag OFF → team only (24h) → canary 5% (24–48h) → 25% → 50% → 100% → watch 1 week, then remove flag.
- **Advance / hold / roll back gates:**

| Signal | Advance | Hold | Roll back |
|---|---|---|---|
| Error rate | within 10% of baseline | 10–100% above baseline | > 2x baseline |
| p95 latency | within 20% of baseline | 20–50% above baseline | > 50% above baseline |
| Client JS errors | no new error types | < 0.1% of sessions | > 0.1% of sessions |
| Business metrics | neutral or positive | decline < 5% | decline > 5% |

- **Immediate rollback:** Also roll back on a user-report spike, any data-integrity defect, or a security vulnerability.

## 2. Rollback Plan & First Hour

- **Written rollback plan (before rollout):** Document triggers, reversal action (disable flag, or `git revert <commit>` + redeploy), verification step, and who to notify.
- **Recovery targets:** Flag off `< 1m`, app redeploy `< 5m`, DB rollback or forward-fix recovery `< 15m`.
- **First hour after release:**
  - Health endpoint returns `200` and logs flow cleanly.
  - No new error classes or p95/p99 latency regression.
  - One manual smoke pass through the critical user flow; rollback path confirmed (dry-run when possible).

## 3. Feature Flags & Error Budgets

- **Feature flags:** Every flag has an owner and expiry, is tested ON and OFF in CI, is never nested, and is removed within 2 weeks of 100% rollout.
- **Error budget (when SLOs exist):**
  - `> 20%` remaining: ship normally.
  - `0–20%` remaining: slow, closely monitored rollouts only.
  - Exhausted: freeze non-essential feature launches until reliability recovers.

## 4. Production Observability & Alerts

- **Logs:** Structured JSON with stable event name, levels `error`/`warn`/`info`/`debug`, and request ID across every log line, span, and outbound call. Allowlisted fields only—never secrets or full PII.
- **Metrics:** RED (rate, errors, duration) for endpoints and external dependencies; USE (utilization, saturation, errors) for queues, pools, and hosts. Bounded labels only (`method`, `route`, `status_class`)—never `user_id`, email, request ID, full URL, or error text. Report p50/p95/p99, never averages.
- **Tracing (multi-service / async):** OpenTelemetry instrumentation propagating W3C `traceparent`; low head sampling while keeping 100% of errors.
- **Alerts & runbooks:**
  - Alert on user-facing symptoms (error rate, p99 latency, queue age), not causes, with thresholds from SLOs or baseline history.
  - Every alert is actionable and links the repo's runbook location (meaning, first check, escalation). Two severities only: **page** (user-facing, act now) and **ticket** (degradation, act this week).
- **Prove in staging:** Trigger a controlled error and find it by request ID, confirm metric series and label bounds with test traffic, trace one request across services, and fire each new alert once to confirm routing.
