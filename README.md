# CodeTrace

Interactive step-by-step code tracer for Java, JavaScript, and Python hosted on GitHub Pages. Designed as an ultra-minimalist **Monochrome Black & White** instrument with two high-contrast themes: **Dark Monochrome** (default) and **Light Monochrome**.

**Live App:** https://axlbroo16-sudo.github.io/codetrace/

## Highlights
- **Monochrome Black & White UI:** Matte carbon dark surfaces (`#050506`–`#18181b`) paired with crisp `#ffffff` primary actions, plus an inverse `#ffffff` / `#09090b` light theme, 1px quiet hairlines, 4px spacing grid, nested `4/6/8/12px` radii, uniform `16px` stroke-`1.5` line icons, tactile monospace keycaps, and a 2px monochrome trace bar. Zero neon/teal accents, colored glows, radial gradients, backdrop blurs, or decorative emojis.
- **Automatic stage fitting:** The visualizer stage stays at 100% native text crispness while wide linked-list, array, and parallel-table canvases scale automatically via `ResizeObserver` to fit the split pane with zero leftover vertical gaps and graceful horizontal scroll on narrow mobile viewports.
- **Left-panel slow scroll-wheel playback & navigation:** Centered scroll-wheel code track with speed-synced quartic glide during playback, a GPU-composited gliding monochrome playhead (`translate3d`), gentle non-active line dimming while playing, subtle top/bottom edge fade in Viewing mode, damped manual mouse-wheel inertia with line-snap detent (disabled in Edit mode), and full `prefers-reduced-motion` support.
- **Synchronized execution stage:** Switch between `Overview`, `Data stage`, `Line guide`, and `Console` (`JavaApplication18`) right inside the visualizer header while the active-line rail, inline code editor, and timeline scrubber stay locked together.
- **Learning tools:** Simple words vs. technical explanations, Predict Quiz checkpoints, presentation slide mode, live interactive console, parallel-array row linking, custom array/target inputs, variable watchlist pinning, and keyboard shortcuts (`?`).

## Local Setup (Windows / Mac / Linux)
1. **Run the quality and unslop gate (<1 second):**
   ```bash
   python scripts/codetrace_gate.py index.html
   ```
2. **Install the local Git pre-commit hook (Windows PowerShell):**
   ```powershell
   powershell -ExecutionPolicy Bypass -File scripts/install-hook.ps1
   ```
3. **Preview locally on desktop or phone over Wi-Fi:**
   ```bash
   python -m http.server 8000
   ```
   Open `http://localhost:8000` on your computer, or `http://<your-laptop-ip>:8000` on your phone.

## What Is Enforced Automatically
- **`DESIGN.md`**: Locks the Monochrome Black & White direction, Dark & Light Monochrome color ramps, 4px spacing scale, nested radii, weights `400–600`, sentence case, `tabular-nums`, uniform icon stroke, scroll-wheel playhead and automatic stage fitting contracts, motion curve, and WCAG AA `>= 4.5:1` contrast.
- **`scripts/codetrace_gate.py`**: Runs `node --check` syntax validation, blocked dialog checks, Pointer Events, `:focus-visible`, `prefers-reduced-motion`, `100dvh`, 14 required unique DOM IDs, legacy anti-slop & monochrome regressions (`#4ade80`, banned teal `#2dd4bf` / `#0f766e` hex, URI, and rgba values, `pulseDot`, `Inter`, `📌`), anti-zoom regression locks (`.zoom-control`, `zoomSlider`, `zoomValue`, `applyZoom`), and `<style>`-scoped unslop rules (bans `backdrop-filter`, `radial-gradient`, `transition: all`, `text-transform: uppercase`, `font-weight: 700/800/900`, `font-style: italic`, and colored/glowing `box-shadow`, `text-shadow`, or `drop-shadow`; requires `tabular-nums`).
- **`.github/workflows/quality-gate.yml`**: Runs `codetrace_gate.py` and an advisory `impeccable detect` SARIF scan on every push and pull request.

## Attribution
Design system refinement and anti-slop methodology adapted from [unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky ([@heydamir](https://x.com/heydamir)), licensed under CC BY 4.0.
