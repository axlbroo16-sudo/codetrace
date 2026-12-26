# CodeTrace

Interactive step-by-step code tracer for Java, JavaScript, and Python hosted on GitHub Pages. Designed as a calm, exact instrument with two themes: **Dark Graphite** (bench oscilloscope) and **Light Warm Paper** (archival graph notebook).

**Live App:** https://axlbroo16-sudo.github.io/codetrace/

## Highlights
- **Calm instrument UI:** Quiet tinted neutral surfaces, single teal signal accent (`#2dd4bf` dark / `#0f766e` light), 4px spacing grid, nested `4/6/8/12px` radii, uniform `16px` stroke-`1.5` line icons, tactile monospace keycaps, and a 2px signal trace bar. Zero glows, gradients, backdrop blurs, or decorative emojis.
- **Synchronized execution stage:** Switch between `Overview`, `Data stage`, `Line guide`, and `Console` (`JavaApplication18`) right inside the visualizer header while the active-line rail and timeline scrubber stay locked together.
- **Contextual controls:** Inline editing lives in the code panel header; visualizer zoom sits beside the visualizer tabs.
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
- **`DESIGN.md`**: Locks the unslopped direction, Dark Graphite and Light Warm Paper color ramps, 4px spacing scale, nested radii, weights `400–600`, sentence case, `tabular-nums`, uniform icon stroke, motion curve, and WCAG AA contrast.
- **`scripts/codetrace_gate.py`**: Runs `node --check` syntax validation, blocked dialog checks, Pointer Events, `:focus-visible`, `prefers-reduced-motion`, `100dvh`, required/duplicate DOM ID checks, legacy anti-slop regressions (`#4ade80`, `pulseDot`, `Inter`), and `<style>`-scoped unslop rules (bans `backdrop-filter`, `radial-gradient`, `transition: all`, `text-transform: uppercase`, `font-weight: 700/800/900`, `font-style: italic`, and `📌`; requires `tabular-nums`).
- **`.github/workflows/quality-gate.yml`**: Runs `codetrace_gate.py` and an advisory `impeccable detect` SARIF scan on every push and pull request.

## Attribution
Design system refinement and anti-slop methodology adapted from [unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky ([@heydamir](https://x.com/heydamir)), licensed under CC BY 4.0.
