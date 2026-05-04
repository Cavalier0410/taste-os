param(
    [string]$CodexHome = "$HOME\.codex",
    [switch]$Force
)

$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $PSScriptRoot
$source = Join-Path $repoRoot "skill\taste-os"
$destRoot = Join-Path $CodexHome "skills"
$dest = Join-Path $destRoot "taste-os"

if (!(Test-Path $source)) {
    throw "Missing source skill: $source"
}

New-Item -ItemType Directory -Force $destRoot | Out-Null

if ((Test-Path $dest) -and !$Force) {
    throw "Destination already exists: $dest. Re-run with -Force to overwrite."
}

if (Test-Path $dest) {
    Remove-Item -LiteralPath $dest -Recurse -Force
}

Copy-Item -LiteralPath $source -Destination $dest -Recurse -Force
Get-ChildItem -LiteralPath $dest -Recurse -Directory -Filter "__pycache__" | Remove-Item -Recurse -Force
Get-ChildItem -LiteralPath $dest -Recurse -File -Filter "*.pyc" | Remove-Item -Force

Write-Host "Installed TasteOS to $dest"
Write-Host "Restart Codex to pick up new skills."
