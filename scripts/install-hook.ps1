# Installs scripts/codetrace_gate.py as a local Git pre-commit hook on Windows
$ErrorActionPreference = "Stop"
$hookDir = ".git/hooks"
if (-not (Test-Path $hookDir)) {
    Write-Error "Run this from the root of your codetrace Git repository."
    exit 1
}

$hookPath = Join-Path $hookDir "pre-commit"
$hookContent = @"
#!/bin/sh
echo "Running CodeTrace quality & anti-slop gate..."
python scripts/codetrace_gate.py index.html || python3 scripts/codetrace_gate.py index.html
"@

Set-Content -Path $hookPath -Value $hookContent -NoNewline -Encoding Ascii
Write-Host "Installed Git pre-commit hook at $hookPath"
Write-Host "Every 'git commit' now verifies JS syntax, accessibility, and DESIGN.md anti-slop rules automatically."
