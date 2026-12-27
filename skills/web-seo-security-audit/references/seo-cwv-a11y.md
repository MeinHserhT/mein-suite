When to read: Auditing or hardening Technical SEO, AI crawler policy, Core Web Vitals, media/fonts, or WCAG 2.2 AA accessibility.

# Technical SEO, Performance & WCAG 2.2 AA

## Contents

- [1. Crawling & Indexing](#1-crawling--indexing)
- [2. Metadata & Structured Data](#2-metadata--structured-data)
- [3. Performance, Media & CWV](#3-performance-media--cwv)
- [4. Accessibility (WCAG 2.2 AA)](#4-accessibility-wcag-22-aa)
- [5. Links & Opt-In Extras](#5-links--opt-in-extras)

## 1. Crawling & Indexing

- **Sitemaps & robots:** Serve a valid `sitemap.xml` with intended public URLs only, referenced in `robots.txt`.
- **Indexability:** Remove unintended `noindex` meta tags or `X-Robots-Tag` headers on public routes.
- **Canonicals & URLs:** Set non-looping `canonical` tags; enforce HTTPS redirects in `<= 2` hops; use lowercase, readable slugs.
- **Structure & locales:** Keep key pages at shallow click depth with no orphans; add `hreflang` only on multilingual sites.
- **AI crawlers:** Set an explicit `robots.txt` stance for AI bots (e.g., `GPTBot`, `ClaudeBot`, `Google-Extended`) when policy matters; treat `/llms.txt` as informational only.

## 2. Metadata & Structured Data

- **Page metadata:** Give each public page a unique `<title>` (~50–60 chars guideline) and `<meta name="description">` (~120–160 chars guideline) for one primary topic.
- **Social previews:** Verify Open Graph tags (`og:title`, `og:description`, `og:url`, `og:type`) and a valid `og:image`.
- **Headings & media:** Enforce one `<h1>` per page with logical order (`<h1>` → `<h2>` → `<h3>`) and descriptive `alt` text (`alt=""` for decorative images).
- **JSON-LD:** Validate schema matching visible content (`Organization`, `WebSite`, `Article`/`BlogPosting`, `Product`/`Offer`, `BreadcrumbList`; `FAQPage` only for genuine FAQs).

## 3. Performance, Media & CWV

- **p75 targets:** `LCP <= 2.5s`, `INP <= 200ms`, `CLS <= 0.1`, `TTFB < 800ms`, no long tasks `> 50ms`. Label every value `Field (CrUX)`, `Lab`, `Trace`, or `not measured`.
- **Images & LCP:** Serve compressed WebP/AVIF with explicit dimensions, `srcset`/`sizes`, `fetchpriority="high"` on the hero/LCP `<img>` only, and `loading="lazy"` below the fold.
- **Web fonts:** Self-host fonts when privacy/GDPR, strict CSP, or third-party latency requires it; prevent invisible text and layout shifts.
- **bfcache & crawlability:** Avoid `unload` handlers and unnecessary `Cache-Control: no-store` on HTML; defer blocking third-party scripts; keep below-the-fold copy crawlable (not JS-only reveals).
- **Lab measurement (harness-neutral):**
  - Capture a browser DevTools performance trace when installed, or run locally installed `lighthouse <url> --output json` (or reviewed, pinned `npx lighthouse@<version>`).
  - Note: some DevTools Lighthouse integrations audit A11y/SEO/Best Practices but omit Performance—use a performance trace or CLI Lighthouse for lab performance.

## 4. Accessibility (WCAG 2.2 AA)

- **Contrast:** `>= 4.5:1` normal text; `>= 3:1` large text (`>= 24px`, or `>= 18.66px` bold) and non-text UI (borders, icons, focus rings).
- **Semantics & keyboard:** Verify keyboard navigation, visible focus, semantic landmarks, and programmatic form labels.
- **WCAG 2.2 AA criteria:**
  - *Focus & targets:* Focus not obscured by sticky bars (2.4.11), dragging alternatives (2.5.7), minimum target `>= 24x24` CSS px (2.5.8).
  - *Forms & reflow:* Accessible auth allowing paste/password managers (3.3.8), no redundant entry (3.3.7), personal-field `autocomplete` (1.3.5), 320 CSS px reflow (1.4.10), 200% resize (1.4.4), announced status messages (4.1.3).
- **Target-size note:** `24x24` CSS px is the WCAG 2.2 AA floor (SC 2.5.8); for `>= 44px` mobile touch ergonomics, see `mein-frontend-design`.
- **Pinned scanners:** Run installed `axe <url> --exit` (from `@axe-core/cli`; `axe-core` ships no CLI) and `pa11y <url>`, or a reviewed `@<version>` pin after approval—never auto-install unpinned packages.
- **Manual limits:** Automated tools catch ~1/3 of WCAG issues and never prove conformance. Test keyboard, 200% zoom, forced colors, and `prefers-reduced-motion` by hand; cite the criterion per finding; mark screen-reader claims `manual` unless tested with a named browser and AT.

## 5. Links & Opt-In Extras

- **Links:** Fix broken links and note missing high-value internal links.
- **Search Console (opt-in):** Only when requested, provide concise GSC verification and sitemap steps.
- **Legacy scan (opt-in):** Only when requested, run installed `modern-web-guidance legacy-scan <path> --json --telemetry=false` (or reviewed, pinned `npx modern-web-guidance@<version> ... --telemetry=false`). Covers ~20% of guidance; verify each item against `keepWhen`/`dropWhen`.
