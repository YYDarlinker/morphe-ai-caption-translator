# Read-only workspace hygiene audit. Safe on Windows PowerShell 5.1; avoids recursing into huge trees.
[CmdletBinding()]
param()
$ErrorActionPreference = 'Stop'
$repo = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../..'))

function Get-ShallowStats([string]$Path) {
    if (-not (Test-Path -LiteralPath $Path)) {
        return [pscustomobject]@{ Path = $Path; Exists = $false; Items = 0; SizeMB = 0 }
    }
    $items = Get-ChildItem -LiteralPath $Path -Force -ErrorAction SilentlyContinue
    $fileBytes = ($items | Where-Object { -not $_.PSIsContainer } | Measure-Object -Property Length -Sum).Sum
    if ($null -eq $fileBytes) { $fileBytes = 0 }
    [pscustomobject]@{
        Path = $Path.Substring($repo.Length).TrimStart('\')
        Exists = $true
        Items = $items.Count
        TopLevelFilesMB = [math]::Round($fileBytes / 1MB, 2)
    }
}

Write-Output "=== REPOSITORY ==="
Push-Location -LiteralPath $repo
try {
    Write-Output "Root: $repo"
    Write-Output "CommonDir: $(git rev-parse --git-common-dir)"
    Write-Output "Branch: $(git branch --show-current)"
    Write-Output "Worktrees:"
    git worktree list
    Write-Output "Local branches:"
    git branch -vv
    $ignored = git ls-files -ci --exclude-standard
    Write-Output "Tracked-but-ignored count: $(($ignored | Where-Object { $_ }).Count)"
    if ($ignored) { $ignored | ForEach-Object { Write-Output "  IGNORED TRACKED: $_" } }
} finally {
    Pop-Location
}

Write-Output ""
Write-Output "=== WORKSPACE DIRECTORIES (SHALLOW) ==="
@('work\toolchain','work\gradle-home','work\maven-local','work\android-user-home','work\apks','work\inputs','work\runs','work\experiments','work\temp','work\pycache','build\verification','validation\runs','.tmp') |
    ForEach-Object { Get-ShallowStats (Join-Path $repo $_) } | Format-Table -AutoSize

Write-Output "=== ROBOLECTRIC TEMP CHECK (SAFE) ==="
$testTemp = Join-Path $repo 'work\test-temp'
$nativeCount = 0
$runCount = 0
if (Test-Path -LiteralPath $testTemp) {
    foreach ($proj in (Get-ChildItem -LiteralPath $testTemp -Directory -Force -ErrorAction SilentlyContinue)) {
        foreach ($run in (Get-ChildItem -LiteralPath $proj.FullName -Directory -Force -ErrorAction SilentlyContinue)) {
            $runCount++
            $native = Get-ChildItem -LiteralPath $run.FullName -Directory -Filter 'robolectric-nativeruntime*' -Force -ErrorAction SilentlyContinue
            $nativeCount += $native.Count
        }
    }
}
Write-Output "work\test-temp run-* dirs: $runCount | robolectric-nativeruntime* dirs: $nativeCount"

Write-Output ""
Write-Output "=== REQUIRED OFFLINE INFRASTRUCTURE ==="
foreach ($rel in @('work\toolchain\jdk-21','work\toolchain\android-sdk','work\toolchain\python\python.exe','work\toolchain\robolectric','work\gradle-home','work\maven-local','work\apks','work\inputs')) {
    $ok = Test-Path -LiteralPath (Join-Path $repo $rel)
    Write-Output ("  [{0}] {1}" -f $(if ($ok) { 'OK' } else { 'MISSING' }), $rel)
}
