# CodeTrace (`axljohn-playgo`)

Interactive step-by-step algorithm and Java/JS/Python code visualizer hosted on GitHub Pages.

## Quick Local Setup (Windows / Mac / Linux)
1. **Verify the app locally (takes <1 second):**
   ```bash
   python scripts/playgo_gate.py index.html
   ```
2. **Install the local Git pre-commit gate (Windows PowerShell):**
   ```powershell
   powershell -ExecutionPolicy Bypass -File scripts/install-hook.ps1
   ```
3. **Preview on your laptop & Samsung Galaxy A16 5G over local Wi-Fi:**
   ```bash
   python -m http.server 8000
   ```
   Open `http://localhost:8000` on your laptop, or `http://<your-laptop-ip>:8000` on your phone.

## What's Enforced Automatically
- **`DESIGN.md`**: Locks the obsidian/cobalt-teal dark workbench + paper-notebook light palette, `Plus Jakarta Sans` + `JetBrains Mono`, and WCAG AA contrast.
- **`scripts/playgo_gate.py`**: Blocks JS syntax errors (`node --check`), missing Pointer Events, missing `:focus-visible` / `prefers-reduced-motion`, legacy AI-slop tells, and accidental DOM ID regressions.
- **`.github/workflows/quality-gate.yml`**: Runs `playgo_gate.py` + `impeccable detect` automatically on every push and pull request.
