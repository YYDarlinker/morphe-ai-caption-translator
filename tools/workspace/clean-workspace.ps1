# Safe workspace cleaner. Defaults to dry-run; pass -Apply to delete allowlisted expired temp artifacts.
[CmdletBinding()]
param(
    [switch]$Apply,
    [int]$RetentionDays = 7,
    [switch]$IncludeTemporaryRuns
)
$ErrorActionPreference = 'Stop'
$repo = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../..'))
$repoPrefix = $repo.TrimEnd('\') + '\'
$cutoff = (Get-Date).AddDays(-$RetentionDays)

# Collect registered worktree roots so they are never touched.
Push-Location -LiteralPath $repo
try {
    $worktrees = @(git worktree list --porcelain | Where-Object { $_ -like 'worktree *' } | ForEach-Object {
        [IO.Path]::GetFullPath($_.Substring(9))
    })
} finally {
    Pop-Location
}

# Abort if active Java/Gradle processes appear to be running from this repository.
$active = Get-CimInstance Win32_Process -Filter "Name='java.exe' OR Name='javaw.exe'" -ErrorAction SilentlyContinue |
    Where-Object { $_.CommandLine -and $_.CommandLine.ToLowerInvariant().Contains($repo.ToLowerInvariant()) }
if ($active -and $Apply) {
    throw "Refusing to clean while Java/Gradle processes reference this repository. Stop them first."
}

function Test-SafeCandidate([string]$TargetPath) {
    $full = [IO.Path]::GetFullPath($TargetPath)
    if (-not $full.StartsWith($repoPrefix, [StringComparison]::OrdinalIgnoreCase)) { return $false }
    $protected = @('work\toolchain','work\gradle-home','work\maven-local','work\android-user-home','work\apks','work\inputs','build\verification\st211rc3','validation\runs\st211rc3')
    foreach ($p in $protected) {
        $protFull = Join-Path $repo $p
        if ($full -ieq $protFull -or $full.StartsWith($protFull + '\', [StringComparison]::OrdinalIgnoreCase)) { return $false }
    }
    foreach ($wt in $worktrees) {
        if ($wt -ieq $repo) { continue }
        if ($full -ieq $wt -or $full.StartsWith($wt + '\', [StringComparison]::OrdinalIgnoreCase) -or $wt.StartsWith($full + '\', [StringComparison]::OrdinalIgnoreCase)) {
            return $false
        }
    }
    $item = Get-Item -LiteralPath $full -Force -ErrorAction SilentlyContinue
    if ($null -eq $item) { return $false }
    if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) { return $false }
    return $true
}

$targets = New-Object System.Collections.Generic.List[string]

# 1. Expired robolectric-nativeruntime* dirs and empty run-* dirs under work/test-temp
$testTemp = Join-Path $repo 'work\test-temp'
if (Test-Path -LiteralPath $testTemp) {
    foreach ($proj in (Get-ChildItem -LiteralPath $testTemp -Directory -Force -ErrorAction SilentlyContinue)) {
        foreach ($run in (Get-ChildItem -LiteralPath $proj.FullName -Directory -Force -ErrorAction SilentlyContinue)) {
            if ($run.LastWriteTime -le $cutoff) {
                foreach ($native in (Get-ChildItem -LiteralPath $run.FullName -Directory -Filter 'robolectric-nativeruntime*' -Force -ErrorAction SilentlyContinue)) {
                    if (Test-SafeCandidate $native.FullName) { $targets.Add($native.FullName) }
                }
                if ((Get-ChildItem -LiteralPath $run.FullName -Force -ErrorAction SilentlyContinue).Count -eq 0) {
                    if (Test-SafeCandidate $run.FullName) { $targets.Add($run.FullName) }
                }
            }
        }
    }
}

# 2. Python bytecode caches and work/temp contents older than retention
foreach ($cacheDir in @('work\pycache', '.github\scripts\__pycache__', 'tools\__pycache__')) {
    $p = Join-Path $repo $cacheDir
    if ((Test-Path -LiteralPath $p) -and (Test-SafeCandidate $p)) {
        foreach ($child in (Get-ChildItem -LiteralPath $p -Force -ErrorAction SilentlyContinue)) {
            if (Test-SafeCandidate $child.FullName) { $targets.Add($child.FullName) }
        }
    }
}
$workTemp = Join-Path $repo 'work\temp'
if (Test-Path -LiteralPath $workTemp) {
    foreach ($child in (Get-ChildItem -LiteralPath $workTemp -Force -ErrorAction SilentlyContinue | Where-Object { $_.LastWriteTime -le $cutoff })) {
        if (Test-SafeCandidate $child.FullName) { $targets.Add($child.FullName) }
    }
}

# 3. Optional expired temporary runs under work/runs and .tmp
if ($IncludeTemporaryRuns) {
    foreach ($runRoot in @('work\runs', '.tmp')) {
        $p = Join-Path $repo $runRoot
        if (Test-Path -LiteralPath $p) {
            foreach ($child in (Get-ChildItem -LiteralPath $p -Force -ErrorAction SilentlyContinue | Where-Object { $_.LastWriteTime -le $cutoff })) {
                if (Test-SafeCandidate $child.FullName) { $targets.Add($child.FullName) }
            }
        }
    }
}

$mode = if ($Apply) { 'APPLY' } else { 'DRY-RUN' }
Write-Output "clean-workspace [$mode] RetentionDays=$RetentionDays Candidates=$($targets.Count)"
foreach ($t in $targets) {
    $rel = $t.Substring($repoPrefix.Length)
    if ($Apply) {
        Remove-Item -LiteralPath $t -Recurse -Force
        Write-Output "  DELETED: $rel"
    } else {
        Write-Output "  WOULD DELETE: $rel"
    }
}
if (-not $Apply) {
    Write-Output "Dry-run complete. Re-run with -Apply to remove listed candidates."
}
