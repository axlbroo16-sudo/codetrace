# CodeTrace

Interactive step-by-step algorithm and Java/JavaScript/Python code visualizer hosted on GitHub Pages with a **Frosted Glass Studio** interface (Dark & Light modes).

**Live App:** https://axlbroo16-sudo.github.io/codetrace/

## Highlights
- **Frosted Glass Studio UI:** Floating translucent glass toolbar, module rail, split code/visualizer windows, and playback dock over an atmospheric radial backdrop (with opaque `@supports` fallback).
- **Hero Stage + View Switcher:** Switch between `Overview`, `Data Stage`, `Line Guide`, and `Console` (`JavaApplication18`) right inside the visualizer header.
- **Contextual Controls:** Code editing lives in the Code panel header; visualizer zoom lives beside the visualizer tabs.
- **Interactive Learning Tools:** Simple Words vs. Technical explanations, Predict Quiz checkpoints, Presentation Slide Mode, Live Interactive Console, parallel-array row linking, custom array/target inputs, variable watchlist pinning, and full keyboard shortcuts (`?`).

## Quick Local Setup (Windows / Mac / Linux)
1. **Verify the app locally (takes <1 second):**
   ```bash
   python scripts/codetrace_gate.py index.html
   ```
2. **Install the local Git pre-commit gate (Windows PowerShell):**
   ```powershell
   powershell -ExecutionPolicy Bypass -File scripts/install-hook.ps1
   ```
3. **Preview on your laptop & phone over local Wi-Fi:**
   ```bash
   python -m http.server 8000
   ```
   Open `http://localhost:8000` on your laptop, or `http://<your-laptop-ip>:8000` on your phone.

## What's Enforced Automatically
- **`DESIGN.md`**: Locks the Frosted Glass Studio dark/light tokens, `backdrop-filter` glass layers, `Plus Jakarta Sans` + `JetBrains Mono`, and WCAG AA contrast.
- **`scripts/codetrace_gate.py`**: Blocks JS syntax errors (`node --check`), missing Pointer Events, missing `:focus-visible` / `prefers-reduced-motion` / `backdrop-filter`, legacy anti-slop tells, and accidental DOM ID regressions.
- **`.github/workflows/quality-gate.yml`**: Runs `codetrace_gate.py` + `impeccable detect` automatically on every push and pull request.
