$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $PSScriptRoot
$skillRoot = Join-Path $repoRoot "skill\taste-os"

python (Join-Path $skillRoot "scripts\lint_taste_os.py") $skillRoot
python -m unittest discover -s (Join-Path $repoRoot "tests") -p "test_*.py"

Write-Host "TasteOS validation passed."
