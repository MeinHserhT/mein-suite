When to read: Designing an external/cross-service API, evolving response or error schemas, or implementing idempotent mutating endpoints and webhooks.

# API Contracts & Idempotency

## Contents

- [1. Contract-First Boundaries](#1-contract-first-boundaries)
- [2. Paradigm-Neutral Shapes](#2-paradigm-neutral-shapes)
- [3. Additive Evolution](#3-additive-evolution)
- [4. Canonical Idempotency Protocol](#4-canonical-idempotency-protocol)

## 1. Contract-First Boundaries

- **Single schema:** Maintain one canonical contract per boundary (OpenAPI, AsyncAPI, Protobuf, GraphQL SDL, JSON Schema, or typed RPC).
- **Schema first:** Change the contract first, regenerate types, implement, and test against real serialized payloads.

## 2. Paradigm-Neutral Shapes

- **Honor repo conventions:** Follow the codebase's transport and error format (REST, RFC 9457 `application/problem+json`, GraphQL, gRPC, tRPC, or Server Actions)—never force a foreign REST shape.
- **Greenfield REST defaults (only with no house convention):**
  - One consistent error envelope (e.g., `{ error: { code, message, details? } }` or RFC 9457) with semantic status codes (`400`, `401`, `403`, `404`, `409` conflict, `422` validation, `500`).
  - Resource-oriented plural paths, allowing clear action sub-paths (e.g., `/orders/{id}/cancel`) where natural.
  - Paginate unbounded lists (cursor pagination for mutable sets); small fixed lists need no pagination theatre.

## 3. Additive Evolution

- **Extend by addition:** Add optional fields rather than forking parallel versions.
- **Coordinate removals:** Never drop, rename, or tighten types in place; use this skill's deprecation and validator-before-writer rollout rules.

## 4. Canonical Idempotency Protocol

Apply to payments, order writes, webhooks, and any retried mutation:

- **Key origin:** Supplied by the client or initiating event, never generated inside retry middleware.
- **Atomic claim:** Claim via unique-constraint insert storing `in_progress` and a canonical payload hash—never check-then-act.
- **Conflict & replay:** Same key + same payload → replay stored result; different body → `422`; in-flight duplicate → `409` (or `202` with status URL).
- **Retention & security:** Retain keys longer than the longest retry chain; pair with transaction row locks and webhook signature verification per `web-seo-security-audit`.
