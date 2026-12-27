When to read: Designing non-trivial UI motion/transitions, choosing OSS UI/motion registries, pulling interaction references, or checking runtime library caveats.

# Motion Craft & Curated UI Registries

## Contents
- [1. Compositor-Only & Tactile Motion Patterns](#1-compositor-only--tactile-motion-patterns)
- [2. Open-Source Component & Motion Registries](#2-open-source-component--motion-registries)
- [3. Real-App Motion Reference Libraries](#3-real-app-motion-reference-libraries)
- [4. Runtime Caveats & QA Checks](#4-runtime-caveats--qa-checks)

## 1. Compositor-Only & Tactile Motion Patterns

- **Mechanism over adjectives:** Specify non-trivial transitions by **trigger → what stays anchored → how it settles** (never vague `"make it smooth"` or flat opacity fades). Adapt reference patterns into local design tokens; never copy third-party pixels, logos, or unlicensed media.
- **Compositor-only discipline:** Animate `transform` and `opacity` (CSS `linear()` easing or JS springs). Never animate `mask-position` inside SVG/CSS filter or displacement chains—it forces per-frame CPU repaints that re-execute the filter pipeline.
- **Pick patterns that fit the domain:**
  - *Asymmetric modals:* Exit faster than they enter so dismissals feel decisive.
  - *Direct-manipulation sheets:* Track pointer 1:1 during drag, then hand release velocity into an underdamped spring via `translateY()` (never layout `height`).
  - *Tooltips:* Grow from attachment `transform-origin` (subtle `transform` overshoot only—never bounce `opacity`); slide one traveling tooltip across adjacent toolbar controls.
  - *Progress & stacked toasts:* Stagger typing dots (~100 ms) into incoming content; enter new toasts via `translateY` while receding older ones (`scale(0.92)` + dim) inside a **pre-mounted** `role="status"` live container.
  - *Drag-and-drop & milestones:* Lift grabbed items (`~110%`), shift siblings to open a landing gap, and always pair with a keyboard alternative. For milestone bursts, flip functional state (`✓ Paid`) first, mark particles `pointer-events: none` + `aria-hidden="true"`, and disable under `prefers-reduced-motion`.
  - *Contextual toggles:* Pair boolean switches (`role="switch"`, `aria-checked`) with `State · consequence` microcopy and a redundant thumb-icon swap alongside color change.

## 2. Open-Source Component & Motion Registries

Prefer read-only registry MCPs, `/llms.txt`, or pinned local CLI installs over generating complex motion or charts from scratch:

| Resource | GitHub Repository | License | Best For | Agent / Install Notes |
|---|---|---|---|---|
| **Transitions.dev** | https://github.com/Jakubantalik/transitions.dev | Custom (free core + Pro) | 66+ zero-dep CSS transitions with `prefers-reduced-motion` guards | Installed or pinned `transitions-dev` CLI; ships `SKILL.md` |
| **Libraries.dev** | https://github.com/Jakubantalik/Libraries.dev | MIT | AI-app UI wrappers (image dissolve, thinking orbs, voice glow, border beam) | React / SwiftUI / React Native npm wrappers |
| **BoardUI** | https://github.com/BoardUI/boardui | MIT (free tier) | Accessible React + Tailwind + React Aria + TanStack Table dashboards & charts | Includes agentic UI blocks (`Agent Thinking`, `Composer`) |
| **beUI** | https://github.com/starc007/ui-components | MIT | Animated Web + React Native components (`Bookshelf`, `Dock`, `Bottom Sheet`) | `shadcn` registry + MCP |
| **UIArc (Arc UI)** | https://github.com/kuratlielia/uiarc | MIT (free tier) | High-density TSX + CSS Modules screens & blocks (with/without Tailwind) | Read-only MCP (`uiarc.dev/api/mcp`) + `llms.txt` |
| **EvilCharts** | https://github.com/legions-developer/evilcharts | MIT | Animated `shadcn/ui` Recharts & Apache ECharts components with loading states | Installed/pinned `shadcn` CLI + `/llms.txt` |
| **Bencho** | https://github.com/cabralorenzo/bencho | Custom / MIT free | Tactile interactive React blocks + synthesized Web Audio UI feedback | Registry JSON + live parameter playground |
| **Fragma UI** | https://github.com/minh-kendo25/Fragma-UI | MIT | Large React component/motion catalog (incl. Loading & 404) + `Match`/`Vibe`/`Auto` prompts | **Supply-chain note:** not on npmjs.org; clone repo and run local `node cli.mjs` / `mcp.mjs` instead of unpinned self-hosted `.tgz` |

## 3. Real-App Motion Reference Libraries

- **Open UI** (https://github.com/21ar/open-ui · gallery https://openui.lol/): 2,400+ real-app recordings paired with `DESIGN.md` guides and `AI.md` (`guides/index.json`).
  - *Sparse checkout only* (full repo exceeds 5 GB due to video; text guides are ~15 MB):
    ```bash
    git clone --depth=1 --filter=blob:none --sparse https://github.com/21ar/open-ui.git
    git -C open-ui sparse-checkout set AI.md APPS.md browse guides
    ```
  - *License caution:* Repo has no `LICENSE` file; study trigger/anchor/settle mechanics only and re-implement cleanly with local tokens.
- **Browser-first galleries:** `dedly.co` (4-stack motion prompts + `prefers-reduced-motion` checks), `60fps.design` (60fps iOS/web timing references), `pixlpin.com` (UI clips), `prompt-motion.com` (motion templates).

## 4. Runtime Caveats & QA Checks

- **Bottom sheets:** Avoid `emilkowalski/vaul` (explicitly unmaintained); build on maintained gesture/spring primitives (e.g., `motiondivision/motion` + native `<dialog>` / ARIA APG semantics).
- **Confetti / particle bursts:** `catdad/canvas-confetti` defaults to `disableForReducedMotion: false`; always pass `disableForReducedMotion: true` and `useWorker: true` where supported.
- **Lottie / dotLottie:** Use modern `@lottiefiles/dotlottie-web` / `dotlottie-react` / `dotlottie-wc` (https://github.com/LottieFiles/dotlottie-web) instead of deprecated `@lottiefiles/react-lottie-player`; minify JSON and provide reduced-motion static states.
- **Motion QA:** Scrub non-trivial animations at **¼× slow motion** in DevTools Animation Inspector to catch wrong `transform-origin`, snapping settles, or non-composited repaints; verify mouse, touch, and keyboard paths.
