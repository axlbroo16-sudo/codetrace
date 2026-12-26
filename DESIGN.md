# CodeTrace (`codetrace`) — Frosted Studio Glass Design System Contract

This document is the single source of truth for visual design, glass elevation layers, typography, contrast, layout hierarchy, and anti-slop rules in `codetrace`. Any AI agent or contributor editing `index.html` MUST preserve these tokens and pass `python3 scripts/codetrace_gate.py index.html`.

## 1. Visual Direction
- **Identity:** Frosted Glass Dev Studio — calm, high-legibility floating glass windows over a subtle atmospheric studio backdrop (never generic neon-green hacker UI or garish decorative blobs).
- **Signature Mark:** Static geometric SVG trace-node icon (`.brand-mark`). Never use pulsing status dots (`pulseDot`).
- **Layout Architecture:**
  - Floating glass top toolbar (`header.toolbar`): Brand + grouped Language/Example capsule (left), `Simple Words | Technical` pill toggle (center), `Quiz`, `Present`, Theme, `?`, and `Run` (right).
  - Contextual panel controls: `#editToggleBtn` lives in the **Code Panel header**; `.zoom-control` (`#zoomSlider`) lives in the **Visualizer header** alongside `#vizTabs`.
  - Segmented visualizer tabs (`#vizTabs`): `Overview`, `Data Stage`, `Line Guide`, and `Console` (auto-hidden outside `JavaApplication18`). The live Scope card sits first in `Overview` so data structures are immediately visible above the fold.
  - Floating glass playback dock (`footer.playback-bar`) with crisp SVG transport icons.

## 2. Frosted Glass Layers & Color Tokens (WCAG AA >= 4.5:1)
- **Atmospheric Backdrop (`.app-shell::before`):** Fixed radial ambient washes + subtle 24px micro-dot grid so glass surfaces refract soft depth without cluttering content.
- **Glass Elevation:** Use `backdrop-filter: blur(var(--glass-blur)) saturate(155%)` (with `-webkit-backdrop-filter` and `--glass-blur-heavy: 24px` for floating bars/modals) plus top-edge specular highlight `inset 0 1px 0 var(--glass-specular)`.
- **Fallback:** Always maintain `@supports not ((backdrop-filter: blur(1px)) or (-webkit-backdrop-filter: blur(1px)))` with opaque dark/light surface tokens.

### Dark Glass Studio (Default)
| Role | Token | Value |
| :--- | :--- | :--- |
| App Base | `--bg-app` | `#0b0f17` |
| Floating Bar / Dock | `--glass-bar` | `rgba(14, 20, 31, 0.72)` |
| Split Panel / Code | `--glass-panel`, `--glass-code` | `rgba(16, 23, 36, 0.62)`, `rgba(12, 17, 27, 0.74)` |
| Cards / Elevated / Hover | `--glass-card`, `--glass-elevated`, `--glass-hover` | `rgba(20, 28, 44, 0.62)`, `rgba(255, 255, 255, 0.055)`, `rgba(255, 255, 255, 0.105)` |
| Borders / Specular | `--glass-border`, `--glass-border-strong`, `--glass-specular` | `rgba(255,255,255,0.10)`, `rgba(255,255,255,0.17)`, `rgba(255,255,255,0.12)` |
| Text (Primary / Secondary / Muted) | `--text-primary`, `--text-secondary`, `--text-muted` | `#f1f5f9`, `#cbd5e1`, `#94a3b8` |
| Primary Accent (Cobalt-Teal) | `--accent`, `--accent-text` | `#2dd4bf`, `#042f2e` |
| Semantic (Info / Warn / Danger) | `--info`, `--warn`, `--danger` | `#38bdf8`, `#fbbf24`, `#fb7185` |

### Light Frosted Studio (`[data-theme="light"]`)
| Role | Token | Value |
| :--- | :--- | :--- |
| App Base | `--bg-app` | `#e9eff6` |
| Floating Bar / Panel / Code | `--glass-bar`, `--glass-panel`, `--glass-code` | `rgba(255,255,255,0.74)`, `rgba(255,255,255,0.70)`, `rgba(255,255,255,0.86)` |
| Text (Primary / Secondary / Muted) | `--text-primary`, `--text-secondary`, `--text-muted` | `#0f172a`, `#334155`, `#475569` |
| Primary Accent (Forest-Teal) | `--accent`, `--accent-text` | `#0f766e`, `#ffffff` |
| Semantic (Info / Warn / Danger) | `--info`, `--warn`, `--danger` | `#1d4ed8`, `#b45309`, `#be123c` |

## 3. Typography & Hierarchy
- **UI Sans:** `Plus Jakarta Sans` (never fall back to `Inter` as primary face).
- **Code & Metrics:** `JetBrains Mono`.
- **Semantic Landmarks:** Exactly one `<h1>` (`CodeTrace`), `<h2>` for Scope & Module cards, `<h3>` for Console & sub-sections.

## 4. Interaction, Accessibility & Mobile Rules
- **Pointer Events:** Timeline scrubber (`#scrubberWrap`) and split resizer (`#resizer`) MUST use Pointer Events (`pointerdown`/`pointermove`/`pointerup`) with `touch-action: none` for touchscreens.
- **Reduced Motion:** Always include `@media (prefers-reduced-motion: reduce)`.
- **Focus States:** Always include `:focus-visible` outlines using `var(--accent)`.
- **Viewport:** Use `100dvh` with `100vh` fallback so mobile browser chrome never clips the playback dock.
- **Responsive Mobile (`<= 900px`):** Edge-to-edge layout (removing floating outer margins) with segmented Code/Visualizer tabs and touch targets >= 38px.
- **Security:** Escape all dynamic user-entered strings via `escapeHtml()`. Never use `alert()`, `confirm()`, or `prompt()`.
