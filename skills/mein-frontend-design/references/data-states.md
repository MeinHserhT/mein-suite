When to read: Implementing or reviewing data-backed screens, async panels, filtered lists, dialogs, or interactive forms under `mein-frontend-design` §5.

# Five Data States & Resilient Forms

Distilled from Sajid, *"The UI Screens You Forgot to Design"*, plus dialog and overflow safeguards.

## Contents

- [1. Loading & Skeletons](#1-loading--skeletons)
- [2. Optimistic Updates](#2-optimistic-updates)
- [3. Empty States (`null` vs. `[]`)](#3-empty-states-null-vs-)
- [4. Scoped & Partial Errors](#4-scoped--partial-errors)
- [5. Resilient Forms & Dialogs](#5-resilient-forms--dialogs)
- [6. Overflow, Missing Fields & Pluralization](#6-overflow-missing-fields--pluralization)

## 1. Loading & Skeletons

- **Mounted chrome:** Keep sidebar, title, search, and headers rendered; swap only the data container.
- **Anti-flash timing:** Delay spinners `~500 ms` so fast loads never flash; once visible, hold `>= 200 ms`.
- **Long waits:** Show current step and progress on multi-second jobs (imports, syncs, exports).
- **Zero-CLS skeletons:** Match skeleton row height, columns, and card geometry to real content.
- **Dimmed refresh:** On re-fetch, keep existing rows visible and dimmed until fresh data arrives instead of showing skeletons.

## 2. Optimistic Updates

- **Allowed:** Apply immediately and roll back with an error on failure only for low-risk reversible toggles (checkboxes, favorites, tags).
- **Forbidden:** Never use optimistic writes for payments, deletes, permissions, or irreversible mutations; show pending state until confirmed.

## 3. Empty States (`null` vs. `[]`)

- **Model explicitly:** Start unloaded collections as `null` (loading/skeleton), never `[]` (confirmed empty); never reset cached data to `[]` on fetch failure.
- **Three causes** (never generic `No data`):
  1. **First-time:** Short headline (`~3–4` words), one context sentence, one primary CTA.
  2. **No match:** Echo query/filter with a one-click `Clear` / `Reset` button.
  3. **All-done:** Acknowledge completion clearly without error phrasing.

## 4. Scoped & Partial Errors

- **Actionable copy:** Replace `Something went wrong` with plain cause, whose side failed (input, network, service), `Try again`, and a copyable error/request ID when retries fail.
- **Widget scoping:** Contain failures to the failing panel so sibling widgets stay usable.
- **Partial failures:** For subset failures (e.g., `1 of 5` accounts failed), show exact counts, per-item recovery, and a persistent inline/nav warning—toasts dismiss while failures persist.

## 5. Resilient Forms & Dialogs

- **Submit lock:** Lock button width before showing an inline spinner (no jump) and ignore duplicate clicks until settled.
- **Preserve inputs:** Keep entered values on failure and show a top summary error for one-click retry.
- **Validation:** Validate on blur/submit (never mark untouched or mid-typing fields red). Clear each error as soon as valid; pair red styling with icon + text.
- **Dialog open-reset:** Reset local form state on closed → open transitions (or selection switch), never mid-edit on parent re-renders.

## 6. Overflow, Missing Fields & Pluralization

- **Stress inputs:** Check missing fields, giant numbers, long names, and spaceless strings (URLs, domains, hashes, IDs).
- **Missing values:** Never render `undefined` or `NaN`. Fall back missing icons to a default icon, show missing values as `Not set` or `—`, and exclude them from sums.
- **Compact numbers:** Exact `< 1,000`; compact (`1.2K`, `3.4M`) above when space is tight.
- **Wrapping & ellipsis:** Break spaceless strings with `overflow-wrap: anywhere` and 2-line `line-clamp`. Add `min-width: 0` on flex/grid children so `text-overflow: ellipsis` shrinks cleanly.
- **Plurals:** Handle `0`, `1`, and `many` explicitly (never `1 results`).
