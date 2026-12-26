#!/usr/bin/env python3
"""Zero-dependency quality & unslop gate for codetrace (CodeTrace).

Runs in <1s locally (Windows/Mac/Linux), in Git pre-commit hooks, and in GitHub Actions.
Exit code 0 = PASS, Exit code 1 = FAIL (blocks commit/deploy with root-cause fix hints).
"""

from __future__ import annotations
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REQUIRED_IDS = [
    "langSelect", "exampleSelect", "runBtn", "codeViewer", "codeTextarea",
    "scrubberWrap", "playPauseBtn", "themeToggleBtn", "shortcutsModal",
    "copyCodeBtn", "algoControlsBar", "metricsStrip",
    "vizTabs", "editToggleBtn", "zoomSlider",
]

def check_codetrace(html_path: Path) -> dict:
    text = html_path.read_text(encoding="utf-8")
    errors: list[dict] = []

    def fail(rule: str, msg: str, fix: str) -> None:
        errors.append({"rule": rule, "message": msg, "fix": fix})

    # 1. Inline JS syntax via node --check
    script_match = re.search(r"<script>([\s\S]*)</script>", text)
    if not script_match:
        fail("MISSING_SCRIPT", "No inline <script> block found.", "Restore the main application <script> block.")
    else:
        js = script_match.group(1)
        node = shutil.which("node") or shutil.which("nodejs")
        if node:
            with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as tmp:
                tmp.write(js)
                tmp_path = Path(tmp.name)
            try:
                res = subprocess.run([node, "--check", str(tmp_path)], capture_output=True, text=True, timeout=15)
                if res.returncode != 0:
                    fail("JS_SYNTAX", f"JavaScript syntax error: {res.stderr.strip()[:200]}", "Fix the syntax error before committing.")
            finally:
                tmp_path.unlink(missing_ok=True)

        # Blocked browser dialogs
        if re.search(r"(?<![\w.$])(alert|confirm|prompt)\s*\(", js):
            fail("BLOCKED_DIALOG", "Found alert()/confirm()/prompt() call.", "Use showToast() or an in-page modal instead.")

        # Pointer events required for mobile scrubber
        if "pointerdown" not in js:
            fail("MOBILE_TOUCH", "Scrubber/resizer missing Pointer Events.", "Use pointerdown/pointermove/pointerup with setPointerCapture.")

    # 2. Legacy anti-slop & Unslopped Design Contract checks (DESIGN.md)
    if "#4ade80" in text.lower():
        fail("SLOP_PALETTE", "Legacy acid-green (#4ade80) found.", "Use DESIGN.md signal accent (#2dd4bf dark / #0f766e light) or toned semantic positive colors.")
    if "pulsedot" in text.lower():
        fail("SLOP_PULSE_DOT", "Pulsing brand status dot (pulseDot) found.", "Keep the static SVG .brand-mark logo per DESIGN.md.")
    if "family=inter:" in text.lower():
        fail("SLOP_FONT", "Default Inter font link found.", "Use Plus Jakarta Sans + JetBrains Mono per DESIGN.md.")
    if "📌" in text:
        fail("UNSLOP_EMOJI", "Pinned emoji (📌) found in HTML.", "Replace emoji icons with 16px stroke-1.5 SVG line icons per DESIGN.md.")

    # Scope CSS unslop checks strictly to <style>...</style> so embedded example code never false-positives
    style_blocks = re.findall(r"<style\b[^>]*>([\s\S]*?)</style>", text, flags=re.IGNORECASE)
    if not style_blocks:
        fail("MISSING_STYLE", "No <style> block found.", "Restore the main application <style> block.")
    else:
        css = re.sub(r"/\*[\s\S]*?\*/", "", "\n".join(style_blocks))
        if re.search(r"backdrop-filter", css, flags=re.IGNORECASE):
            fail("UNSLOP_BACKDROP", "Found backdrop-filter inside <style>.", "Use flat tinted neutral surface steps and hairlines instead of blur/glassmorphism per DESIGN.md.")
        if re.search(r"radial-gradient", css, flags=re.IGNORECASE):
            fail("UNSLOP_GRADIENT", "Found radial-gradient inside <style>.", "Remove radial washes/blobs and use flat neutral surfaces per DESIGN.md.")
        if re.search(r"transition:\s*all", css, flags=re.IGNORECASE):
            fail("UNSLOP_TRANSITION_ALL", "Found transition: all inside <style>.", "Transition explicit properties only (color, background-color, border-color, opacity, transform).")
        if re.search(r"text-transform:\s*uppercase", css, flags=re.IGNORECASE):
            fail("UNSLOP_UPPERCASE", "Found text-transform: uppercase inside <style>.", "Use sentence case everywhere per DESIGN.md.")
        if re.search(r"font-weight:\s*[789]00", css, flags=re.IGNORECASE):
            fail("UNSLOP_WEIGHT", "Found font-weight 700/800/900 inside <style>.", "Use weights 400-600 only per DESIGN.md.")
        if re.search(r"font-style:\s*italic", css, flags=re.IGNORECASE):
            fail("UNSLOP_ITALIC", "Found font-style: italic inside <style>.", "Remove italic emphasis per DESIGN.md.")
        if not re.search(r"tabular-nums", css, flags=re.IGNORECASE):
            fail("UNSLOP_TABULAR", "Missing tabular-nums inside <style>.", "Apply font-variant-numeric: tabular-nums to metrics, counters, and line numbers per DESIGN.md.")

    # 3. Accessibility & Responsive checks
    if "<h1" not in text.lower():
        fail("A11Y_HEADING", "Missing semantic <h1> heading.", "Add an <h1> for the CodeTrace brand title.")
    if "focus-visible" not in text:
        fail("A11Y_FOCUS", "Missing :focus-visible CSS rules.", "Add :focus-visible outlines using var(--accent).")
    if "prefers-reduced-motion" not in text:
        fail("A11Y_MOTION", "Missing @media (prefers-reduced-motion: reduce).", "Add a reduced-motion media query in <style>.")
    if "100dvh" not in text:
        fail("MOBILE_VIEWPORT", "Missing 100dvh mobile viewport height.", "Add height: 100dvh alongside 100vh on html, body, .app-shell.")

    # 4. Required core DOM IDs (regression lock)
    found_ids = set(re.findall(r'\bid=["\']([^"\']+)["\']', text))
    missing_ids = [i for i in REQUIRED_IDS if i not in found_ids]
    if missing_ids:
        fail("REGRESSION_IDS", f"Missing required DOM IDs: {', '.join(missing_ids)}", "Restore removed controls or update REQUIRED_IDS intentionally.")

    # 5. Duplicate ID check
    all_ids = re.findall(r'\bid=["\']([^"\']+)["\']', text)
    dupes = sorted({i for i in all_ids if all_ids.count(i) > 1})
    if dupes:
        fail("DUPLICATE_ID", f"Duplicate HTML IDs: {', '.join(dupes)}", "Ensure every id attribute is unique.")

    return {
        "file": str(html_path),
        "errors_count": len(errors),
        "errors": errors,
        "verdict": "PASS" if not errors else "FAIL",
    }

def main() -> int:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("index.html")
    if not target.exists():
        print(f"ERROR: File not found: {target}", file=sys.stderr)
        return 1
    report = check_codetrace(target)
    print(json.dumps(report, indent=2))
    return 0 if report["verdict"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
