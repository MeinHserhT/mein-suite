When to read: Running a Tier 2 / full security audit, hardening auth/billing/multi-tenant APIs, auditing CI supply chains, or checking AI/RAG and repo agent configs.

# 43-Vector Web, API & Agent Security Catalog

Check only threat groups matching the stack; collapse inapplicable groups into one `N/A` line. Original IDs (`v#1..#43`) are kept for traceability.

## Contents

- [1. Auth, Session & Identity](#1-auth-session--identity) — *users / auth*
- [2. Access Control & Business Logic](#2-access-control--business-logic) — *tenant / billing data*
- [3. Injection, Parsers & Uploads](#3-injection-parsers--uploads) — *backends / parsers / files*
- [4. Browser, Transport & Perimeter](#4-browser-transport--perimeter) — *HTTP / proxy / frontend*
- [5. Crypto, Secrets & Artifacts](#5-crypto-secrets--artifacts) — *all projects*
- [6. Supply Chain, Email & Ops](#6-supply-chain-email--ops) — *deps / CI / email / prod*
- [7. AI, RAG & Agent Configs](#7-ai-rag--agent-configs) — *only if repo uses AI/RAG or agent hooks/MCPs*

## 1. Auth, Session & Identity

- **Username Length / Truncation (`v#2`):** Enforce strict length limits on usernames/passwords to prevent truncation bypasses (e.g., 52+ or 72+ byte limits).
- **SAML Forgery (`v#3`):** If SAML is used, enforce XML signature validation, audience/recipient checks, and XML signature-wrapping defenses.
- **OAuth / OIDC Email Spoofing (`v#4`):** Never trust unverified email claims (e.g., Microsoft or custom OIDC); match immutable IDs (`sub`/`oid`) and verified status. Enforce PKCE, `state`, and a redirect-URI allowlist.
- **GraphQL 2FA Alias Brute-Force (`v#5`):** Cap query depth, complexity, and alias batching; rate-limit per resolver/action, not just per HTTP request.
- **2FA Replay (`v#6`):** Make TOTP/OTP codes single-use by tracking used codes across their validity window.
- **JWT Algorithm Confusion (`v#8`):** Hardcode allowed verification algorithms (e.g., `RS256` only) so public keys cannot act as HMAC secrets; verify `exp`, `iss`, and `aud`.
- **Unicode Username Cloning (`v#20`):** Normalize usernames (NFKC) and reject confusable or mixed-script homographs.
- **Account Enumeration (`v#21`):** Return uniform errors and comparable timing across login, signup, and password reset.
- **Password Reset Pollution & Host Poisoning (`v#25`):** Validate `email` as a single string (reject arrays/objects) and build reset links from a hardcoded canonical origin, never `Host` headers.
- **Stale Sessions After Password Change (`v#26`):** Revoke active sessions, refresh tokens, and JWTs (session invalidation or `token_version` / `password_changed_at`) immediately on password change/reset.
- **Password, Session & Cookie Storage (`v#38`):**
  - Hash passwords with argon2, scrypt, or bcrypt (`>= 12` rounds); add lockout/stuffing defenses and MFA for sensitive operations.
  - Set session cookies `HttpOnly; Secure; SameSite=Lax` (or `Strict`), ideally `__Host-` with `Path=/` and bounded lifetime; no auth tokens or PII in `localStorage`; reset tokens single-use, `<= 1h` expiry.

## 2. Access Control & Business Logic

- **RLS Bypass via Views & Columns (`v#12`):** Enforce caller RLS on views (e.g., Postgres `security_invoker = true`). RLS limits rows, not columns—revoke broad `UPDATE`/`INSERT` and grant writes only on safe columns.
- **Unauthenticated API & PII Exposure (`v#22`):** Require auth and role/ownership checks by default; never expose bulk user lists or raw PII—use allowlisted DTOs and pagination.
- **Entitlement & Mass-Assignment Bypass (`v#23`):** Enforce paid/admin gates server-side from trusted DB/billing state; never trust client flags (`is_premium`, `role`) or unallowlisted update fields.
- **Billing Webhook Desync (`v#24`):** Verify signatures on refund, revocation, chargeback, and cancellation webhooks (Stripe, App Store, Play Store) and handle replays/out-of-order deliveries idempotently; see `mein-ship-operate`.
- **Soft-Deleted Data Exposure (`v#28`):** Filter or redact/null soft-deleted fields server-side across APIs, queries, search indexes, and exports—never hide only in UI.
- **Public Object Storage (`v#33`):** Keep upload buckets private with listing off; authorize downloads server-side via short-lived signed URLs or ACL-checked endpoints.
- **Race Conditions & Idempotency (`v#41`):** Run balance, quota, and inventory mutations inside transactions with row locks (`SELECT ... FOR UPDATE`) or atomic conditional updates. Verify atomic unique-constraint claiming on idempotency keys; see `mein-ship-operate` for the HTTP/key contract.

## 3. Injection, Parsers & Uploads

- **ReDoS (`v#7`):** Audit regexes on untrusted input for catastrophic backtracking; use linear-time patterns or safe parsers.
- **Prototype Pollution (`v#16`):** Block `__proto__`, `constructor`, and `prototype` in object merges/clones; avoid unsafe dynamic property writes.
- **SSTI (`v#17`):** Never pass untrusted user input directly into template compilation or rendering.
- **XXE Injection (`v#18`):** Disable DTDs and external entity resolution in all XML parsers.
- **EXIF/GPS & Upload Validation (`v#29`):** Cap upload size at the proxy, verify type via magic bytes (never client MIME/filename), strip EXIF/GPS and re-encode with a pixel cap, and store under generated names outside web root.
- **SQL / NoSQL / Command Injection & SSRF (`v#36`):**
  - Parameterize every query and pass OS commands as argument arrays (`execFile`), never concatenated strings.
  - On user-influenced fetches, allowlist scheme/host, resolve DNS and block loopback, link-local (`169.254.169.254`), and private IPv4/IPv6 ranges, forbid redirects, and pin the resolved IP.
- **Deserialization & Path Traversal (`v#42`):** Never deserialize untrusted data into objects. Resolve symlinks and confine user-influenced paths to an allowlisted root; check depth and ownership before destructive ops.

## 4. Browser, Transport & Perimeter

- **HTTP/2 Rapid Reset (`v#1`):** Keep reverse proxies/runtimes patched and rate-limit stream resets.
- **HTTP Request Smuggling (`v#9`):** Align `Content-Length` / `Transfer-Encoding` handling across proxies and backends.
- **Web Cache Poisoning (`v#10`):** Prevent unkeyed headers (`X-Forwarded-Host`, `X-Original-URL`) from altering cached responses.
- **Rate Limit Spoofing (`v#11`):** Never blindly trust `X-Forwarded-For` / `X-Real-IP`; configure trusted proxies by hop count. Rate-limit auth (~10/15 min) via a shared store in multi-instance/serverless prod (in-memory only as a `shortcut:` on single-node MVP).
- **CSWSH (`v#19`):** Validate `Origin` on WebSocket handshakes (`403` otherwise) and use CSRF-resistant tokens, never query-string tokens.
- **Browser & Frontend Security (`v#34`):**
  - Set strict CSP (`script-src 'nonce-{RANDOM}' 'strict-dynamic'` or hashes, `object-src 'none'`, `base-uri 'none'`, `frame-ancestors`; flag `'unsafe-eval'` and host allowlists; roll out via `Report-Only`).
  - Audit dangerous sinks (`innerHTML`, `outerHTML`, `document.write`, `eval`, string `setTimeout`); use `textContent` for text, a vetted sanitizer (`DOMPurify`, or native `element.setHTML()` where supported) for HTML, and Trusted Types without pass-throughs.
  - Compare `event.origin` with strict `===` in `message` handlers and set a target origin in `postMessage`. Derive WebAuthn `rpId` server-side; when exposing browser agent tools (e.g., WebMCP), validate args in `execute` and confirm destructive/financial actions in-app.
- **CSRF (`v#37`):** Require a synchronizer token, session-bound signed double-submit cookie, or Fetch Metadata accepting only `Sec-Fetch-Site: same-origin`/`none` (with `Origin`/`Referer` fallback). `SameSite` alone is insufficient; `GET` never mutates state.
- **Transport, Headers & CORS (`v#39`):**
  - `301`/`308` HTTP → HTTPS; send `Strict-Transport-Security: max-age=31536000` (ramp up first; `includeSubDomains`/`preload` only when all subdomains use HTTPS).
  - Send `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, `X-Frame-Options: DENY` (or `SAMEORIGIN` + `frame-ancestors` if embedded), and `Permissions-Policy` disabling unused sensors.
  - Use an explicit CORS allowlist; never reflect arbitrary `Origin` or pair `*` with credentials.

## 5. Crypto, Secrets & Artifacts

- **Predictable Tokens (`v#13`):** Replace `Math.random()` for tokens/IDs/secrets with a CSPRNG (`crypto.randomBytes`, `crypto.randomUUID`).
- **Timing Attacks (`v#14`):** Use constant-time comparison (`crypto.timingSafeEqual`) for tokens, hashes, and secrets.
- **Padding Oracles (`v#15`):** Use authenticated encryption (AES-GCM) or signed cookies instead of unauthenticated CBC.
- **Source Maps & Build Artifacts (`v#31`):** Block public `.map` files in prod (upload hidden maps privately). Return `404`/`403` for `/.git/HEAD`, `/.git/config`, `.env*`, `/docker-compose.yml`, `/package.json`, lockfiles, and `/.npmrc` (directory `403` alone is not enough).
- **Debug & Secret Leaks (`v#32`):** Disable debug (`APP_DEBUG=false`), return generic errors, and redact credentials from logs. Scan staged diffs (`git diff --cached -i -G'password|secret|api_key|token' --name-only`); rotate pushed secrets before purging history.

## 6. Supply Chain, Email & Ops

- **Email Spoofing (`v#30`):** Require DNS `SPF`, `DKIM`, and enforcing `DMARC` (`p=quarantine`/`p=reject`) on sending and parked domains (flag as manual DNS action when outside repo).
- **Dependency & CI Supply Chain (`v#40`):**
  - Audit committed lockfiles (`npm audit --audit-level=high`, `pnpm audit`, `pip-audit`, `cargo audit`), triage critical/high by reachability, and never run `npm audit fix --force`.
  - Use reproducible installs (e.g., `npm ci --ignore-scripts`; verify `npm audit signatures`), verify canonical registry ownership against name-squatting, reject unpinned self-hosted `.tgz` tarballs, and add SRI `integrity` + `crossorigin="anonymous"` on third-party scripts.
  - Pin GitHub Actions to full commit SHAs, scope `id-token: write` to deploy jobs only, pass untrusted `${{ github.* }}` via `env:` (never inline in `run:`), and audit AI-triggered workflows (`issue_comment`, `pull_request_target`).
- **Logging, Fail-Closed & Privacy (`v#43`):**
  - Log auth/access failures (without secrets/PII), fail closed on errors, and enforce input size caps and timeouts.
  - Encrypt PII at rest and in backups with working deletion/export; on Tier 2 public production sites, serve `/.well-known/security.txt` with `Contact:` and unexpired `Expires:`.

## 7. AI, RAG & Agent Configs

- **Cross-Tenant AI / RAG (`v#27`):**
  - Enforce server-side user/tenant scoping in every vector query, file lookup, and tool call before retrieval—never rely on prompts for isolation.
  - Treat model output as untrusted input (never into `eval`, SQL, shell, `innerHTML`, or paths), validate tool args, confirm destructive actions, and cap tokens, rate, and recursion depth.
- **Agent, Skill, MCP & Session Hygiene (`v#35`):**
  - Pre-scan third-party `SKILL.md`, hooks, and MCP configs before install for secrets, wildcard shell rules (e.g., `Bash(*)`, `npx *`), hook injection, silenced errors (`|| true`, `2>/dev/null`), missing deny lists (`~/.ssh`, `~/.aws`, `**/.env*`), and unpinned MCPs or self-hosted `.tgz` tarballs.
  - Pair un-sandboxed harnesses with container/VM isolation and deterministic pre-execution CLI hooks blocking destructive ops and `.env` reads. For web-reading agents (`Cookie = Key`), enforce read-only boundaries, ban host-browser cookie scraping, and lock isolated profiles (`0700`/`0600`).
  - Detect hidden zero-width/bidi characters via `rg -nP '[\x{200B}\x{200C}\x{200D}\x{2060}\x{FEFF}\x{202A}-\x{202E}]'` (needs PCRE2; portable fallback: `python3` regex for `[\u200b-\u200d\u2060\ufeff\u202a-\u202e]`).
  - Run installed `agentshield scan --path .` when available, or reviewed, pinned `npx ecc-agentshield@<version> scan --path . --min-severity medium` (exit 2 = critical).
