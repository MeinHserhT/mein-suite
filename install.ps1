<#
.SYNOPSIS
Install, update, or uninstall the mein-suite Antigravity plugin on Windows.

.PARAMETER Workspace
Optional project root directory. When omitted, installs globally to
$HOME\.gemini\config\plugins\mein-suite.

.PARAMETER Ref
Git branch or tag to install (default: main).

.PARAMETER Uninstall
Remove the installed mein-suite plugin directory.

.PARAMETER DryRun
Print planned actions without changing files.
#>
[CmdletBinding()]
param(
    [string]$Workspace = "",
    [string]$Ref = "main",
    [switch]$Uninstall,
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"
$RepoUrl = if ($env:MEIN_SUITE_REPO) { $env:MEIN_SUITE_REPO } else { "https://github.com/MeinHserhT/mein-suite.git" }

if ([string]::IsNullOrWhiteSpace($Workspace)) {
    $Target = Join-Path $HOME ".gemini\config\plugins\mein-suite"
} else {
    $Target = Join-Path $Workspace ".agents\plugins\mein-suite"
}

if ($Uninstall) {
    if (-not (Test-Path $Target)) {
        Write-Host "Nothing to remove: $Target does not exist."
        exit 0
    }
    $Manifest = Join-Path $Target "plugin.json"
    if (-not (Test-Path $Manifest) -or -not ((Get-Content $Manifest -Raw) -match '"mein-suite"')) {
        throw "Refusing to remove ${Target}: missing mein-suite plugin.json marker."
    }
    if ($DryRun) {
        Write-Host "[dry-run] Remove-Item -Recurse -Force $Target"
    } else {
        Remove-Item -Recurse -Force $Target
        Write-Host "Removed mein-suite from $Target"
    }
    exit 0
}

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    throw "git is required."
}

$GitDir = Join-Path $Target ".git"
if (Test-Path $GitDir) {
    Write-Host "Updating mein-suite in $Target (ref: $Ref)..."
    $Dirty = git -C $Target status --porcelain
    if ($Dirty) {
        throw "Refusing to update ${Target}: local uncommitted changes exist."
    }
    if ($DryRun) {
        Write-Host "[dry-run] git -C $Target fetch --depth=1 origin $Ref && checkout"
    } else {
        git -C $Target fetch --depth=1 origin $Ref
        git -C $Target show-ref --verify --quiet "refs/remotes/origin/$Ref"
        if ($LASTEXITCODE -eq 0) {
            git -C $Target checkout -q -B $Ref "refs/remotes/origin/$Ref"
        } else {
            git -C $Target checkout -q FETCH_HEAD
        }
    }
} elseif (Test-Path $Target) {
    throw "Refusing to overwrite ${Target}: directory exists and is not a git clone."
} else {
    Write-Host "Installing mein-suite to $Target (ref: $Ref)..."
    $Parent = Split-Path -Parent $Target
    if ($DryRun) {
        Write-Host "[dry-run] New-Item -ItemType Directory -Force $Parent"
        Write-Host "[dry-run] git clone --depth=1 --branch $Ref $RepoUrl $Target"
    } else {
        New-Item -ItemType Directory -Force -Path $Parent | Out-Null
        git clone --depth=1 --branch $Ref $RepoUrl $Target
    }
}

Write-Host "Done. mein-suite is ready at: $Target"
