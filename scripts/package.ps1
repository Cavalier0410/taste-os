$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $PSScriptRoot
$source = Join-Path $repoRoot "skill\taste-os"
$dist = Join-Path $repoRoot "dist"
$zip = Join-Path $dist "taste-os.zip"
$stagingRoot = Join-Path $dist ".package"
$stagingSkill = Join-Path $stagingRoot "taste-os"

if (!(Test-Path $source)) {
    throw "Missing source skill: $source"
}

New-Item -ItemType Directory -Force $dist | Out-Null

if (Test-Path $zip) {
    Remove-Item -LiteralPath $zip -Force
}

if (Test-Path $stagingRoot) {
    Remove-Item -LiteralPath $stagingRoot -Recurse -Force
}

New-Item -ItemType Directory -Force $stagingRoot | Out-Null
Copy-Item -LiteralPath $source -Destination $stagingRoot -Recurse -Force
Get-ChildItem -LiteralPath $stagingSkill -Recurse -Directory -Filter "__pycache__" | Remove-Item -Recurse -Force
Get-ChildItem -LiteralPath $stagingSkill -Recurse -File -Filter "*.pyc" | Remove-Item -Force

Compress-Archive -Path $stagingSkill -DestinationPath $zip -Force
Remove-Item -LiteralPath $stagingRoot -Recurse -Force

Write-Host "Created $zip"
