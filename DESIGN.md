# CodeTrace (`codetrace`) — Unslopped Design System Contract

This document is the single source of truth for visual direction, color ramps, spacing, typography, iconography, motion, accessibility, and automated anti-slop rules in `codetrace`. Any contributor or agent editing `index.html` MUST preserve these tokens and pass `python scripts/codetrace_gate.py index.html`.

## 1. Unslop Direction
- **Product:** Step-by-step code tracer for Java, JavaScript, and Python learners.
- **Character:** Exact, calm, tactile.
- **World:** Bench oscilloscope in dark graphite; archival graph notebook in light warm paper.
- **Moments:** Live execution stage plus the synchronized active-line rail and timeline scrubber.
- **Signature:** Tactile monospace keycaps and a 2px signal trace bar.

Keep the chrome quiet so color and attention stay on the execution stage, current line, and live data mutations.

## 2. Color Ramps & Tokens (WCAG AA >= 4.5:1)
Use a single neutral ramp per theme, three text roles (primary, secondary, muted), quiet hairlines (`primary text` at 8% opacity), and one teal signal accent. Never tint app surfaces into loud colors, and never spread hue gradients, glows, colored shadows, radial washes, or decorative blobs across the chrome.

### Dark Graphite (Default)
| Role | Token Value | Notes |
| :--- | :--- | :--- |
| Deepest surface (rail, header/dock) | `#0f0f10` | Recessed instrument frame |
| Page background | `#141415` | Calm neutral canvas |
| Card / panel | `#19191b` | Flat surface step, no blur |
| Raised (active row, input, keycap) | `#232325` | Quiet elevation step |
| Hairline border | `rgba(237, 237, 237, 0.08)` | Primary text at 8% opacity |
| Text (primary / secondary / muted) | `#ededed` / `#a1a1a6` / `#85858b` | Three roles only |
| Primary CTA (fill / text) | `#ededed` / `#0f0f10` | High-contrast neutral action |
| Signal accent | `#2dd4bf` | Active trace, selection, focus ring (use dark text on fill) |

### Light Warm Paper (`[data-theme="light"]`)
| Role | Token Value | Notes |
| :--- | :--- | :--- |
| Deepest surface (rail, header/dock) | `#f1ece2` | Recessed archival margin |
| Page background | `#f7f4ee` | Warm graph-notebook paper |
| Card / panel | `#fdfbf7` | Flat paper sheet, soft neutral shadow only when needed |
| Raised (active row, input, keycap) | `#efe9df` | Quiet elevation step |
| Hairline border | `rgba(31, 27, 22, 0.08)` | Primary text at 8% opacity |
| Text (primary / secondary / muted) | `#1f1b16` / `#5e554a` / `#6e6559` | Three roles only |
| Primary CTA (fill / text) | `#1f1b16` / `#fdfbf7` | High-contrast ink action |
| Signal accent | `#0f766e` | Active trace, selection, focus ring (use `#fdfbf7` text on fill) |

### Semantic Status Colors
Keep semantic colors toned to sit quietly inside each ramp and strictly for meaning (never decorative):
- **Positive:** `#4cc38a` on dark / `#16a34a` on light (never legacy acid green `#4ade80`).
- **Negative / error:** `#e5484d` on dark / `#dc2626` on light.
- **Depth:** On dark, rely on surface steps and hairlines (plus optional `inset 0 1px 0 rgba(255, 255, 255, 0.12)` top edge highlight). On light, keep shadows neutral, soft, and small (`0 1px 2px rgba(0, 0, 0, 0.05)`).

## 3. Spacing, Layout & Nested Radii
- **4px spacing scale:** `4, 8, 12, 16, 20, 24, 32, 40, 48, 64` px. A 2px nudge is allowed only inside compact controls.
- **Padding by density:** Compact panels and sidebars `16px`, cards `20–24px`, page edges `24–32px`. Row heights `32px` compact, `36px` default, `40–44px` touch.
- **Nested radii (`4 / 6 / 8 / 12px`):** Inner radius equals outer radius minus padding, never below `4px`.
  - Keycaps, tags, compact chips: `4px` or `6px`
  - Controls, rows, inputs, buttons: `8px`
  - Cards and split panels: `12px`
- **Layout architecture:**
  - Top toolbar (`header.toolbar`): Brand mark + wordmark and grouped Language/Example selector (left), `Simple words | Technical` toggle (center), `Quiz`, `Present`, Theme, `?`, and `Run` (right).
  - Code panel header: `#editToggleBtn` and copy action (`#copyCodeBtn`).
  - Visualizer header: `#vizTabs` (`Overview`, `Data stage`, `Line guide`, `Console` for `JavaApplication18`) alongside `.zoom-control` (`#zoomSlider`).
  - Live Scope card sits first in `Overview` so data structures appear above the fold.
  - Bottom playback dock (`footer.playback-bar`) with uniform SVG transport icons and scrubber (`#scrubberWrap`).

## 4. Typography, Copy & Iconography
- **UI sans:** `Plus Jakarta Sans` (never fall back to `Inter` as primary face).
- **Code, metrics & keycaps:** `JetBrains Mono`.
- **Weights:** `400` and `500` by default, `600` at most for rare emphasis. Never use `700`, `800`, or `900`. Hierarchy comes from size and color, not heavy weight.
- **Case & style:** Sentence case everywhere. Zero `text-transform: uppercase` tracked labels and zero `font-style: italic` for emphasis. Small text never uses negative letter spacing.
- **Figures:** Always set `font-variant-numeric: tabular-nums` on line numbers, step counters, metrics, indices, and timers so values stay aligned while stepping.
- **Semantic landmarks:** Exactly one `<h1>` (`CodeTrace`), `<h2>` for Scope & Module cards, `<h3>` for Console and sub-sections.
- **Copy tone:** Plain, exact, calm. Zero exclamation marks in interface text, no trailing periods on labels/buttons/captions, no hype words, no decorative greeting headlines.
- **Icon set:** Single uniform `16px` stroke-`1.5` line icon set (Lucide-style SVGs) inheriting secondary or muted text color. Align icons in one column with a fixed `8px` gap to labels. Zero emojis (`📌`, etc.) anywhere in UI chrome or labels.

## 5. Motion, Anti-Slop Locks & Performance
- **Banned styles & effects:** Zero glows, zero hue or `radial-gradient` fills, zero decorative blobs or ambient washes, zero `backdrop-filter` blur/glassmorphism, zero emojis, zero exclamation marks in UI copy, zero `transition: all`, zero `hover:scale`, and zero looping animations (`pulseDot`, shimmer, breathing glows).
- **Easing & durations:** One curve, `cubic-bezier(0.22, 1, 0.36, 1)`.
  - Hover, press, toggles: `120–180ms` (press scale `0.97–0.98`)
  - Popovers, menus, modals: `160–220ms`
  - Entrances and panel reveals: `300–500ms` (rise `6–12px`)
- **Compositor-only transitions:** Explicitly transition only `color`, `background-color`, `border-color`, `opacity`, and `transform`. Never animate layout properties (`width`, `height`, `top`, `left`, margins) or large blurs. Use GPU `translate3d` for animated pointer badges.

## 6. Interaction, Accessibility & Mobile Rules
- **Pointer events:** Timeline scrubber (`#scrubberWrap`) and split resizer (`#resizer`) MUST use Pointer Events (`pointerdown` / `pointermove` / `pointerup`) with `touch-action: none` for touchscreens.
- **Reduced motion:** Always include `@media (prefers-reduced-motion: reduce)`.
- **Focus visibility:** Always include `:focus-visible` outlines using the theme accent (`#2dd4bf` dark / `#0f766e` light).
- **Viewport:** Use `100dvh` with a `100vh` fallback so mobile browser chrome never clips the playback dock.
- **Responsive mobile (`<= 900px`):** Edge-to-edge layout with segmented Code/Visualizer tabs, a non-clipping 2-row playback bar, and touch targets `>= 38px`.
- **Security:** Escape all dynamic user-entered strings via `escapeHtml()`. Never call `alert()`, `confirm()`, or `prompt()`.

## 7. Automated Enforcement & Attribution
- Run `python scripts/codetrace_gate.py index.html` before committing or deploying. It enforces JS syntax (`node --check`), accessibility rules, required unique DOM IDs, legacy anti-slop regressions, and `<style>`-scoped unslop rules (`backdrop-filter`, `radial-gradient`, `transition: all`, `text-transform: uppercase`, `font-weight: 700/800/900`, `font-style: italic`, `tabular-nums`, and banned `📌` emoji).
- Design system methodology adapted from [unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky ([@heydamir](https://x.com/heydamir)), licensed under CC BY 4.0.
