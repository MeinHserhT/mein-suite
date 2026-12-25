# Motion Craft & Curated UI Registries Reference

Load this file on demand when choosing UI/motion component registries, pulling real-world interaction references, or verifying runtime library caveats.

## Contents
1. [Open-Source Component & Motion Registries](#1-open-source-component--motion-registries)
2. [Real-App Motion Reference Libraries & Workflow](#2-real-app-motion-reference-libraries--workflow)
3. [Runtime Caveats & Maintenance Warnings](#3-runtime-caveats--maintenance-warnings)

## 1. Open-Source Component & Motion Registries

Prefer read-only registry MCPs, `/llms.txt`, or `shadcn`/local CLI installs over generating complex motion or charts from scratch:

| Resource | GitHub Repository | License | Best For | Agent / Install Notes |
|---|---|---|---|---|
| **Transitions.dev** | https://github.com/Jakubantalik/transitions.dev | Custom (free core + Pro) | 66+ zero-dependency CSS transitions with `prefers-reduced-motion` guards | `npx transitions-dev list` / `add <slug>`; ships `SKILL.md` |
| **Libraries.dev** | https://github.com/Jakubantalik/Libraries.dev | MIT | AI-app UI wrappers (image dissolve, thinking orbs, voice glow, border beam) | React / SwiftUI / React Native npm wrappers |
| **BoardUI** | https://github.com/BoardUI/boardui | MIT (free tier) | Accessible React + Tailwind + React Aria + TanStack Table dashboards & charts | Includes agentic UI blocks (`Agent Thinking`, `Composer`) |
| **beUI** | https://github.com/starc007/ui-components | MIT | Animated Web + React Native components (`Bookshelf`, `Dock`, `Bottom Sheet`) | `shadcn` registry + MCP + `npx skills add` |
| **UIArc (Arc UI)** | https://github.com/kuratlielia/uiarc | MIT (free tier) | High-density TSX + CSS Modules screens & blocks (works with/without Tailwind) | Read-only MCP (`uiarc.dev/api/mcp`) + `llms.txt` |
| **EvilCharts** | https://github.com/legions-developer/evilcharts | MIT | Animated `shadcn/ui` Recharts & Apache ECharts components with loading states | `npx shadcn@latest add @evilcharts/...` + `/llms.txt` |
| **Bencho** | https://github.com/cabralorenzo/bencho | Custom / MIT free | Tactile interactive React blocks + synthesized Web Audio UI feedback | Registry JSON + live parameter playground |
| **Fragma UI** | https://github.com/minh-kendo25/Fragma-UI | MIT | Large React component/motion catalog (incl. Loading & 404) + `Match`/`Vibe`/`Auto` prompts | **Supply-chain note:** not on npmjs.org; clone repo and run local `node cli.mjs` / `mcp.mjs` instead of unpinned self-hosted `.tgz` |

## 2. Real-App Motion Reference Libraries & Workflow

- **Open UI** (https://github.com/21ar/open-ui · gallery https://openui.lol/): 2,400+ real-app recordings from 500+ apps paired with `DESIGN.md` guides and `AI.md` workflow (`guides/index.json`).
  - **Sparse checkout only:** Full repo exceeds 5 GB due to video files; pull only the ~15 MB text guides:
    ```bash
    git clone --depth=1 --filter=blob:none --sparse https://github.com/21ar/open-ui.git
    git -C open-ui sparse-checkout set AI.md APPS.md browse guides
    ```
  - **License caution:** Repository carries no `LICENSE` file; study trigger/anchor/settle mechanics only and re-implement cleanly with local design tokens—never copy third-party recordings, brand logos, or pixels.
- **Browser-first motion galleries (no repo required):** `dedly.co` (structured 4-stack motion prompts with `Edge cases`, `prefers-reduced-motion`, and `Verify` checks), `60fps.design` (real 60fps iOS/web app recordings for timing calibration), `pixlpin.com` (UI screens & motion clips), and `prompt-motion.com` (code-generated motion prompt templates).

## 3. Runtime Caveats & Maintenance Warnings

- **Bottom sheets:** Avoid `emilkowalski/vaul` (explicitly marked unmaintained); build on maintained gesture/spring primitives (such as `motiondivision/motion` + native `<dialog>` / ARIA APG modal semantics).
- **Confetti / particle bursts:** `catdad/canvas-confetti` defaults to `disableForReducedMotion: false`; always pass `disableForReducedMotion: true` and `useWorker: true` where supported.
- **Lottie / dotLottie:** Use modern `@lottiefiles/dotlottie-web` / `@lottiefiles/dotlottie-react` / `@lottiefiles/dotlottie-wc` (https://github.com/LottieFiles/dotlottie-web) instead of deprecated `@lottiefiles/react-lottie-player` or `lottie-player`; minify JSON assets and pair complex vector switches with `role="switch"` and reduced-motion static states.
- **Compositor check:** Avoid animating `mask-position` inside SVG/CSS displacement or filter chains; stick to `transform` and `opacity` and verify curves at ¼× slow motion in DevTools.
