# CodeTrace (`codetrace`) — Unslopped Design System Contract

This document is the single source of truth for visual direction, monochrome color ramps, spacing, typography, iconography, motion, accessibility, and automated anti-slop rules in `codetrace`. Any contributor or agent editing `index.html` MUST preserve these tokens and pass `python scripts/codetrace_gate.py index.html`.

## 1. Unslop Direction
- **Product:** Step-by-step code tracer for Java, JavaScript, and Python learners.
- **Character:** Exact, calm, tactile.
- **World:** Monochrome studio console — matte carbon dark canvas (default) and crisp archival black-on-white light mode, zero neon.
- **Moments:** Live auto-fitted execution stage plus the synchronized gliding monochrome playhead / scroll-wheel code rail and timeline scrubber.
- **Signature:** Tactile monospace keycaps, crisp 1px hairlines, high-contrast inverted black/white CTAs, and a 2px monochrome trace bar.

Keep the chrome quiet and strictly monochrome so attention stays on the executing line, pointer transitions, and live data mutations without neon or color bleed.

## 2. Monochrome Black & White Color Ramps & Tokens (WCAG AA >= 4.5:1)
Use a single neutral grayscale ramp per theme, three text roles (primary, secondary, muted — all verified `>= 4.5:1` WCAG AA across every surface including the active playhead band), crisp hairlines, and high-contrast monochrome black/white accents. Never introduce teal/neon accents (`#2dd4bf`, `#0f766e`), hue washes, rainbow syntax tokens, colored glows, colored shadows, `radial-gradient` fills, or decorative blobs.

### Dark Monochrome (Default)
| Role | Token | Value | Notes |
| :--- | :--- | :--- | :--- |
| Deepest surface (rail, header/dock) | `--bg-chrome` | `#050506` | Matte carbon instrument frame |
| Page background | `--bg-app` | `#0a0a0b` | Deep neutral canvas |
| Card / panel | `--bg-card` | `#111113` | Flat surface step, zero blur |
| Raised (active row, input, keycap) | `--bg-raised` | `#18181b` | Quiet elevation step |
| Hover surface | `--bg-hover` | `#222226` | Tactile hover step |
| Code canvas & console | `--bg-code` | `#09090b` | Recessed code surface |
| Hairline borders (default / strong) | `--border` / `--border-strong` | `rgba(255, 255, 255, 0.08)` / `0.14` | Crisp 1px hairlines |
| Text (primary / secondary / muted) | `--text-primary` / `-secondary` / `-muted` | `#f4f4f5` / `#a1a1aa` / `#85858f` | All `>= 4.5:1` WCAG AA (`4.85–18.5:1`) |
| Primary CTA (fill / hover / text) | `--btn-primary-bg` / `-hover` / `-text` | `#ffffff` / `#e4e4e7` / `#09090b` | Inverted high-contrast action (`19.9:1`) |
| Active monochrome signal | `--accent` / `--accent-text` | `#ffffff` / `#09090b` | Trace bar, active node, scrubber, focus ring |
| Playhead band / edge / module wash | `--playhead-bg` / `-edge` / `--module-bg` | `rgba(255, 255, 255, 0.08)` / `0.07` / `0.03` | Neutral luminance highlight |

### Light Monochrome (`[data-theme="light"]`)
| Role | Token | Value | Notes |
| :--- | :--- | :--- | :--- |
| Deepest surface (rail, header/dock) | `--bg-chrome` | `#f4f4f5` | Crisp neutral margin |
| Page background | `--bg-app` | `#fafafa` | Bright neutral canvas |
| Card / panel | `--bg-card` | `#ffffff` | Pure white sheet |
| Raised (active row, input, keycap) | `--bg-raised` | `#f4f4f5` | Quiet elevation step |
| Hover surface | `--bg-hover` | `#e4e4e7` | Tactile hover step |
| Code canvas & console | `--bg-code` | `#ffffff` | Crisp white code surface |
| Hairline borders (default / strong) | `--border` / `--border-strong` | `rgba(9, 9, 11, 0.09)` / `0.16` | Crisp 1px neutral hairlines |
| Text (primary / secondary / muted) | `--text-primary` / `-secondary` / `-muted` | `#09090b` / `#52525b` / `#666670` | All `>= 4.5:1` WCAG AA (`5.16–19.9:1`) |
| Primary CTA (fill / hover / text) | `--btn-primary-bg` / `-hover` / `-text` | `#09090b` / `#27272a` / `#ffffff` | Inverted ink action (`19.9:1`) |
| Active monochrome signal | `--accent` / `--accent-text` | `#09090b` / `#ffffff` | Trace bar, active node, scrubber, focus ring |
| Playhead band / edge / module wash | `--playhead-bg` / `-edge` / `--module-bg` | `rgba(9, 9, 11, 0.06)` / `0.08` / `0.025` | Neutral luminance highlight |

### Full-Color Syntax Tokens (Left Code Panel & Right Visualizer Panel)
While outer navigation chrome stays calm and monochrome, the left-side code panel (`#leftPanel` — both Viewing and live Edit modes), inline code previews, and right-side visualizer code values (scope title, step caption, watchlist pills, variable cards, diff pills, metrics, parallel arrays, nodes/pointers, and line-guide token chips) share a unified full-color **Dark** / **Light** syntax palette (weights `400–600`, zero italic; the live editor overlay keeps uniform `font-weight: 400` across tokens so `<pre>` and `<textarea>` characters never drift horizontally):
- **Dark (`--bg-editor: #09090b`, gutter `#0d0d10`):** base `#c5d1de`, `--tok-kw: #d9823b` (keywords & primitives), `--tok-type: #5cc4d0` (classes/types), `--tok-fn: #ffd07a` (methods/calls), `--tok-const: #be95d6` (constants/members), `--tok-str: #84b970` (strings/chars), `--tok-esc: #f09c52` (escapes), `--tok-num: #78b0de` (numbers), `--tok-op: #e88484` (operators), `--tok-ann: #dcd656` (annotations/doc tags), `--tok-com: #7d8590` (comments), `--tok-doc: #74ad68` (Javadoc), `--tok-err: #f46b6b` (syntax diagnostics).
- **Light (`--bg-editor: #ffffff`, gutter `#f4f4f6`):** base `#1e293b`, `--tok-kw: #0033b3`, `--tok-type: #00627a`, `--tok-fn: #7a4b00`, `--tok-const: #7b2cbf`, `--tok-str: #067d17`, `--tok-esc: #b35900`, `--tok-num: #1750eb`, `--tok-op: #b42318`, `--tok-ann: #8a6d00`, `--tok-com: #6b7280`, `--tok-doc: #3d7a3a`, `--tok-err: #d92d20`.
- **Structural states (pure B&W contrast):**
  - Primary active states (active node, primary pointer pill, `ACTIVE` chip, `Editing` badge, active walkthrough index): inverted solid fill (`--accent` bg / `--accent-text` ink, weight `600`).
  - Secondary states (`.ptr-pill.secondary`, `.arr-cell.active-col`, active tabs): raised surface with solid `--border-strong` or `--accent-border`.
  - Tertiary / comparative states (`.ptr-pill.warn`, `.ll-node.sorted`, `.arr-cell.shift-src`, `.code-line.inspected`, inspecting pill): crisp `1px` or `1.5px`/`2px` dashed neutral border.
  - Discarded / inactive states (`.ll-node.dimmed`, `.null-slot`): dotted/dashed border and reduced opacity.
  - Linked-list SVG arrows use `#arrowMono` (`fill="var(--accent)"`, `stroke="var(--accent)"`).

### Whisper-Quiet Semantic Pass/Fail Cues
Reserve muted semantic cues strictly for functional pass/fail meaning in quiz feedback and console status lines — never glowing, never saturated, and never decorative:
- **Positive:** `--positive: #98b4a0` on dark (`7.24–8.88:1`) / `#2d5a3f` on light (`7.03–7.94:1`).
- **Negative / error:** `--danger: #cf8a8d` on dark (`6.04–7.27:1`) / `#8f2d32` on light (`7.10–8.11:1`).
- **Depth:** On dark, rely on surface steps, crisp hairlines, neutral `--top-highlight` (`inset 0 1px 0 rgba(255, 255, 255, 0.06)`), and neutral float shadows (`0 8px 24px rgba(0, 0, 0, 0.48)`). On light, keep shadows strictly neutral and soft (`0 1px 2px rgba(9, 9, 11, 0.06)` and `0 8px 24px rgba(9, 9, 11, 0.08)`).

## 3. Spacing, Layout & Nested Radii
- **4px spacing scale:** `4, 8, 12, 16, 20, 24, 32, 40, 48, 64` px. A 2px nudge is allowed only inside compact controls.
- **Padding by density:** Compact panels and sidebars `16px`, cards `20–24px`, page edges `24–32px`. Row heights `32px` compact, `36px` default, `40–44px` touch.
- **Nested radii (`4 / 6 / 8 / 12px`):** Inner radius equals outer radius minus padding, never below `4px`.
  - Keycaps, tags, compact chips: `4px` or `6px`
  - Controls, rows, inputs, buttons: `8px`
  - Cards and split panels: `12px`
- **Layout architecture:**
  - Top toolbar (`header.toolbar`): Monochrome brand mark + wordmark and grouped Language/Example selector (left), `Simple words | Technical` toggle (center), `Quiz`, `Present`, Theme, `?`, and `Run` (right).
  - Code panel header: `#editToggleBtn`, `#copyCodeBtn`, isolate-module toggle, and viewing/editing mode badge.
  - Left code viewer (`#codeViewer`) & live editor (`#codeEditorWrap`): Centered scroll-wheel track using `--code-wheel-pad` top/bottom padding, Viewing-mode alpha-only linear `mask-image` edge fade (disabled in Edit mode / `#codeTextarea`), GPU-composited `.code-playhead` band + 2px left trace bar, and `.is-playing` non-active line dimming (`opacity: 0.48`). Edit mode renders a scroll-synced full-color FlatLaf `<pre><code>` overlay beneath a transparent `#codeTextarea`, active-line band, dotted indent guides, 80-column margin guide, matching bracket highlights, caret-anchored autocomplete & snippet popup (`#acPopup`), gutter error dots, and live status bar (`#editorStatusBar`).
  - Visualizer header: `#vizTabs` (`Overview`, `Data stage`, `Line guide`, `Console` for `JavaApplication18`) with **Automatic Stage Fitting** (no manual zoom slider — `#vizZoomStage` remains at natural 100% crisp text while `.ll-canvas` and `.parallel-table` auto-fit container width without empty vertical gaps).
  - Live Scope card sits first in `Overview` so data structures appear above the fold.
  - Bottom playback dock (`footer.playback-bar`) with inverted primary play button, uniform SVG transport icons, monochrome scrubber (`#scrubberWrap`), and speed slider.

## 4. Typography, Copy & Iconography
- **UI sans:** `Plus Jakarta Sans` (never fall back to `Inter` as primary face).
- **Code, metrics & keycaps:** `JetBrains Mono` (with `Consolas` fallback).
- **Weights:** `400` and `500` by default, `600` at most for rare emphasis. Never use `700`, `800`, or `900`. Hierarchy comes from size, luminance, and border structure, not heavy weight.
- **Case & style:** Sentence case everywhere. Zero `text-transform: uppercase` tracked labels and zero `font-style: italic` for emphasis. Small text never uses negative letter spacing.
- **Figures:** Always set `font-variant-numeric: tabular-nums` on line numbers, step counters, metrics, indices, and timers so values stay aligned while stepping.
- **Semantic landmarks:** Exactly one `<h1>` (`CodeTrace`), `<h2>` for Scope & Module cards, `<h3>` for Console and sub-sections.
- **Copy tone:** Plain, exact, calm. Zero exclamation marks in interface text, no trailing periods on labels/buttons/captions, no hype words, no decorative greeting headlines.
- **Icon set:** Single uniform `16px` stroke-`1.5` line icon set (Lucide-style SVGs) inheriting text role color. Align icons in one column with a fixed `8px` gap to labels. Zero emojis (`📌`, etc.) anywhere in UI chrome or labels.

## 5. Motion, Anti-Slop Locks & Performance
- **Banned styles & effects:** Zero teal/neon accents (`#2dd4bf`, `#0f766e`), zero legacy acid green (`#4ade80`), zero colored or glowing `box-shadow` / `text-shadow` / `drop-shadow`, zero `radial-gradient` or decorative hue background gradients, zero decorative blobs or ambient washes, zero `backdrop-filter` blur/glassmorphism, zero emojis, zero exclamation marks in UI copy, zero `transition: all`, zero `hover:scale`, and zero looping animations (`pulseDot`, shimmer, breathing glows).
- **Permitted compositor masks:** Alpha-only linear `mask-image` edge fade on `.code-container:not(.is-editing) .code-viewer` is permitted strictly in Viewing mode and must never apply to `#codeTextarea`.
- **Easing & durations:** One curve, `cubic-bezier(0.22, 1, 0.36, 1)`.
  - Hover, press, toggles: `120–180ms` (press scale `0.97–0.98`)
  - Popovers, menus, modals, playback line dimming: `160–220ms`
  - Scroll-wheel glides: quartic ease-out driven in rAF (`160–680ms` speed-synced during playback, `420–620ms` for manual stepping/module jumps, `240ms` for wheel detent settle).
- **Compositor-only transitions:** Explicitly transition only `color`, `background-color`, `border-color`, `opacity`, and `transform`. Never animate layout properties (`width`, `height`, `top`, `left`, margins) or large blurs. Drive `.code-playhead` via `transform: translate3d(0, Y, 0)` inside the same rAF tick as scroll-wheel motion (zero CSS `transform` transition on `.code-playhead`) and use GPU `translate3d` for animated pointer badges.

## 6. Interaction, Accessibility & Mobile Rules
- **Pointer events:** Timeline scrubber (`#scrubberWrap`) and split resizer (`#resizer`) MUST use Pointer Events (`pointerdown` / `pointermove` / `pointerup`) with `touch-action: none` for touchscreens.
- **Reduced motion:** Always include `@media (prefers-reduced-motion: reduce)` and disable rAF scroll-wheel / inertia animations when reduced motion is active.
- **Focus visibility:** Always include `:focus-visible` outlines using monochrome `var(--accent)` (`#ffffff` dark / `#09090b` light).
- **Viewport:** Use `100dvh` with a `100vh` fallback so mobile browser chrome never clips the playback dock.
- **Responsive mobile (`<= 900px`):** Edge-to-edge layout with segmented Code/Visualizer tabs, automatic stage fitting with readable minimum scale floor before horizontal scroll, a non-clipping 2-row playback bar, and touch targets `>= 38px`.
- **Security:** Escape all dynamic user-entered strings via `escapeHtml()`. Never call `alert()`, `confirm()`, or `prompt()`.

## 7. Automated Enforcement & Attribution
- Run `python scripts/codetrace_gate.py index.html` before committing or deploying. It enforces JS syntax (`node --check`), accessibility rules, 14 required unique DOM IDs, zero legacy zoom controls (`.zoom-control`, `zoomSlider`, `zoomValue`, `applyZoom`), banned teal/neon accents (`#2dd4bf`, `#0f766e`, URL-encoded `%23` forms, and teal RGBA), zero colored/glowing shadows inside `<style>`, and `<style>`-scoped unslop rules (`backdrop-filter`, `radial-gradient`, `transition: all`, `text-transform: uppercase`, `font-weight: 700/800/900`, `font-style: italic`, `tabular-nums`, and banned `📌` emoji).
- Design system methodology adapted from [unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky ([@heydamir](https://x.com/heydamir)), licensed under CC BY 4.0.
