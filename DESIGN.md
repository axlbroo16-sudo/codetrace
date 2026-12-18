# CodeTrace (`axljohn-playgo`) — Design System Contract

This document is the single source of truth for visual design, typography, contrast, and anti-slop rules in `axljohn-playgo`. Any AI agent or contributor editing `index.html` MUST preserve these tokens and pass `python3 scripts/playgo_gate.py index.html`.

## 1. Visual Direction
- **Identity:** Engineering Workbench & CS Notebook (calm, high-legibility code tracer — never generic neon-green hacker UI or SaaS glassmorphism).
- **Signature Mark:** Static geometric SVG trace-node icon (`.brand-mark`). Never use pulsing status dots (`pulseDot`) or decorative gradient blobs.

## 2. Color Tokens (WCAG AA >= 4.5:1 for body & muted text)
### Dark Workbench (Default)
| Role | Token | Value |
| :--- | :--- | :--- |
| App / Canvas | `--bg-app`, `--bg-canvas` | `#12151a`, `#111419` |
| Bar / Panel | `--bg-bar`, `--bg-panel` | `#171b22`, `#1a1f27` |
| Elevated / Hover | `--bg-elevated`, `--bg-hover` | `#222832`, `#2b3240` |
| Borders | `--border`, `--border-strong` | `#2a313d`, `#3b4556` |
| Text (Primary / Secondary / Muted) | `--text-primary`, `--text-secondary`, `--text-muted` | `#f1f5f9`, `#b8c2d1`, `#94a3b8` |
| Primary Accent (Cobalt-Teal) | `--accent`, `--accent-text` | `#2dd4bf`, `#042f2e` |
| Semantic (Info / Warn / Danger) | `--info`, `--warn`, `--danger` | `#60a5fa`, `#f59e0b`, `#fb7185` |

### Paper-Notebook Light Theme (`[data-theme="light"]`)
| Role | Token | Value |
| :--- | :--- | :--- |
| App / Canvas / Panel | `--bg-app`, `--bg-canvas`, `--bg-panel` | `#f4f3ef`, `#f7f6f2`, `#ffffff` |
| Text (Primary / Secondary / Muted) | `--text-primary`, `--text-secondary`, `--text-muted` | `#14171c`, `#3f4856`, `#525f70` |
| Primary Accent (Forest-Teal) | `--accent`, `--accent-text` | `#0f766e`, `#ffffff` |

## 3. Typography & Hierarchy
- **UI Sans:** `Plus Jakarta Sans` (never fall back to `Inter` as primary face).
- **Code & Metrics:** `JetBrains Mono`.
- **Semantic Landmarks:** Exactly one `<h1>` (`CodeTrace`), `<h2>` for Scope & Module cards, `<h3>` for Console & sub-sections.

## 4. Interaction, Accessibility & Mobile Rules
- **Pointer Events:** Timeline scrubber (`#scrubberWrap`) and split resizer (`#resizer`) MUST use Pointer Events (`pointerdown`/`pointermove`/`pointerup`) with `touch-action: none` for touchscreens.
- **Reduced Motion:** Always include `@media (prefers-reduced-motion: reduce)`.
- **Focus States:** Always include `:focus-visible` outlines using `var(--accent)`.
- **Viewport:** Use `100dvh` with `100vh` fallback so mobile browser chrome never clips the playback bar.
- **Security:** Escape all dynamic user-entered strings via `escapeHtml()`. Never use `alert()`, `confirm()`, or `prompt()`.
