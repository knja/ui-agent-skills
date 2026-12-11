#Requires -Version 5.1
<#
.SYNOPSIS
Install, update or uninstall portable UI Agent Skills safely.
.DESCRIPTION
Installs skills for Codex and Claude Code at user or project scope.
Requires Windows PowerShell 5.1 or PowerShell 7; no external modules.
Existing identical skills are unchanged. Conflicts are preserved and return 1.
.PARAMETER Update
Synchronize verified, unmodified skills and install missing skills.
.PARAMETER Uninstall
Remove only verified package skills.
.PARAMETER Baseline
Trusted previous package root (contains skills/), for legacy installations.
.PARAMETER Agent
Both (default), codex, or claude.
.PARAMETER Scope
User (default) or project.
.PARAMETER Project
Project root for project scope. Defaults to the current directory.
.PARAMETER DryRun
Report planned actions and conflicts without changing files.
.EXAMPLE
.\install.ps1 -Scope project -Project 'C:\Projects\MyApp' -DryRun
#>
[CmdletBinding()]
param(
    [ValidateSet('both', 'codex', 'claude')]
    [string]$Agent = 'both',
    [ValidateSet('user', 'project')]
    [string]$Scope = 'user',
    [string]$Project = (Get-Location).Path,
    [switch]$DryRun,
    [switch]$Update,
    [switch]$Uninstall,
    [string]$Baseline
)

Set-StrictMode -Version 2.0
$ErrorActionPreference = 'Stop'

function Get-ExistingItem {
    param([string]$Path)
    Get-Item -LiteralPath $Path -Force -ErrorAction SilentlyContinue
}

function Test-ReparsePoint {
    param([System.IO.FileSystemInfo]$Item)
    return ($Item.Attributes -band [System.IO.FileAttributes]::ReparsePoint) -ne 0
}

function Get-FileSha256 {
    param([string]$Path)
    # Use the runtime API directly; module discovery can differ between hosts.
    # Hash raw bytes to keep fingerprints compatible with the Python installer.
    $sha = [Security.Cryptography.SHA256]::Create()
    try {
        $stream = [IO.File]::OpenRead($Path)
        try {
            return [BitConverter]::ToString($sha.ComputeHash($stream)).Replace('-', '')
        } finally { $stream.Dispose() }
    } finally { $sha.Dispose() }
}

function Get-TreeEntries {
    param([string]$Root)
    # Walk explicitly; never descend through symbolic links or junctions.
    $entries = New-Object 'System.Collections.Generic.Dictionary[string,string]' ([System.StringComparer]::Ordinal)
    $pending = New-Object 'System.Collections.Generic.Stack[string]'
    $pending.Push($Root)
    while ($pending.Count -gt 0) {
        $directory = $pending.Pop()
        foreach ($item in Get-ChildItem -LiteralPath $directory -Force) {
            $relative = $item.FullName.Substring($Root.Length + 1)
            if (Test-ReparsePoint $item) {
                throw "Reparse point is not supported: $($item.FullName)"
            }
            if ($item.PSIsContainer) {
                $entries.Add($relative, 'directory')
                $pending.Push($item.FullName)
            } else {
                $entries.Add($relative, 'file:' + (Get-FileSha256 $item.FullName))
            }
        }
    }
    # Return the dictionary itself, not an enumerated collection.
    return ,$entries
}

function Test-SameTree {
    param($Expected, [string]$Target)
    $item = Get-ExistingItem $Target
    if ($null -eq $item -or -not $item.PSIsContainer -or (Test-ReparsePoint $item)) {
        return $false
    }
    try {
        $actual = Get-TreeEntries $item.FullName
        if ($Expected.Count -ne $actual.Count) { return $false }
        foreach ($key in $Expected.Keys) {
            if (-not $actual.ContainsKey($key) -or $Expected[$key] -cne $actual[$key]) {
                return $false
            }
        }
        return $true
    } catch {
        # Unreadable or linked content must never be treated as identical.
        return $false
    }
}

function Assert-SafeDirectory {
    param([string]$Path)
    $item = Get-ExistingItem $Path
    if ($null -ne $item -and (-not $item.PSIsContainer -or (Test-ReparsePoint $item))) {
        throw "Destination is not a regular directory: $Path"
    }
}

function Get-TreeDigest {
    param($Entries)
    $records = New-Object 'System.Collections.Generic.List[string]'
    foreach ($key in $Entries.Keys) {
        $normalized = $key.Replace('\', '/')
        $encoded = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($normalized))
        $records.Add($encoded + ':' + $Entries[$key].ToLowerInvariant())
    }
    $lines = $records.ToArray()
    [Array]::Sort($lines, [StringComparer]::Ordinal)
    $sha = [Security.Cryptography.SHA256]::Create()
    try {
        $bytes = [Text.Encoding]::ASCII.GetBytes([string]::Join("`n", $lines))
        return [BitConverter]::ToString($sha.ComputeHash($bytes)).Replace('-', '').ToLowerInvariant()
    } finally { $sha.Dispose() }
}

function Get-SkillDigest {
    param([string]$Path)
    Assert-SafeDirectory $Path
    $item = Get-ExistingItem $Path
    if ($null -eq $item) { throw "Missing skill directory: $Path" }
    return Get-TreeDigest (Get-TreeEntries $item.FullName)
}

function Read-State {
    param([string]$Path)
    $item = Get-ExistingItem $Path
    if ($null -eq $item) { return $null }
    if ($item.PSIsContainer -or (Test-ReparsePoint $item)) { throw "Unsafe state file: $Path" }
    $value = [IO.File]::ReadAllText($Path).Trim()
    if ($value -cnotmatch '^[0-9a-f]{64}$') { throw "Invalid state file: $Path" }
    return $value
}

function Write-State {
    param([string]$Path, [string]$Digest)
    $parent = [IO.Path]::GetDirectoryName($Path)
    [void][IO.Directory]::CreateDirectory($parent)
    $temp = Join-Path $parent ('.state-' + [guid]::NewGuid().ToString('N'))
    try {
        [IO.File]::WriteAllText($temp, $Digest + "`n", [Text.Encoding]::ASCII)
        if ([IO.File]::Exists($Path)) {
            [IO.File]::Replace($temp, $Path, [NullString]::Value)
        } else {
            [IO.File]::Move($temp, $Path)
        }
    } finally {
        if ([IO.File]::Exists($temp)) { [IO.File]::Delete($temp) }
    }
}

function Invoke-SkillChange {
    param([string]$Folder, [string]$Target, [string]$State, $Expected, [string]$Wanted, $Actual, [string]$Action)
    $stateParent = [IO.Path]::GetDirectoryName($State)
    [void][IO.Directory]::CreateDirectory($stateParent)
    [void][IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($Target))
    $work = Join-Path $stateParent ('.transaction-' + [guid]::NewGuid().ToString('N'))
    [void][IO.Directory]::CreateDirectory($work)
    $stage = Join-Path $work 'new'
    $backup = Join-Path $work 'old'
    $movedOld = $false
    $movedNew = $false
    $committed = $false
    try {
        if ($Action -ne 'UNINSTALL') {
            [void][IO.Directory]::CreateDirectory($stage)
            foreach ($key in $Expected.Keys) {
                $copyTarget = Join-Path $stage $key
                if ($Expected[$key] -eq 'directory') {
                    [void][IO.Directory]::CreateDirectory($copyTarget)
                } else {
                    [void][IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($copyTarget))
                    [IO.File]::Copy((Join-Path $Folder $key), $copyTarget, $false)
                }
            }
            if (-not (Test-SameTree $Expected $stage)) { throw 'Staged copy verification failed.' }
        }
        if ($null -ne $Actual) {
            if ((Get-SkillDigest $Target) -cne $Actual) { throw 'Destination changed during operation.' }
            [IO.Directory]::Move($Target, $backup)
            $movedOld = $true
        }
        if ($Action -ne 'UNINSTALL') {
            [IO.Directory]::Move($stage, $Target)
            $movedNew = $true
            Write-State $State $Wanted
        } else {
            [IO.File]::Delete($State)
        }
        $committed = $true
    } catch {
        $original = $_
        try {
            if ($movedNew) { [IO.Directory]::Move($Target, $stage) }
            if ($movedOld) { [IO.Directory]::Move($backup, $Target) }
        } catch { throw "Rollback failed; preserve recovery files at ${work}: $($_.Exception.Message)" }
        [IO.Directory]::Delete($work, $true)
        throw $original
    } finally {
        if ($committed) {
            try { [IO.Directory]::Delete($work, $true) }
            catch { throw "Operation committed; cleanup failed. Recovery files: ${work}: $($_.Exception.Message)" }
        }
    }
}

try {
    if ($Update -and $Uninstall) { throw 'Update and Uninstall are mutually exclusive.' }
    if ($Baseline -and -not ($Update -or $Uninstall)) { throw 'Baseline requires Update or Uninstall.' }
    if ($Scope -eq 'user') {
        $base = if ($env:OS -eq 'Windows_NT') { $env:USERPROFILE } else { $HOME }
        if ([string]::IsNullOrWhiteSpace($base)) { throw 'User home directory is unavailable.' }
    } else {
        $base = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Project)
    }
    $base = [IO.Path]::GetFullPath($base)
    $source = Join-Path $PSScriptRoot 'skills'
    Assert-SafeDirectory $source
    $folders = @(Get-ChildItem -LiteralPath $source -Directory -Force | Where-Object {
        Test-Path -LiteralPath (Join-Path $_.FullName 'SKILL.md') -PathType Leaf
    } | Sort-Object Name)
    if ($folders.Count -eq 0) { throw "No skills found in $source" }
    $expectedTrees = @{}
    $expectedDigests = @{}
    foreach ($folder in $folders) {
        if (Test-ReparsePoint $folder) { throw "Linked source skill: $($folder.FullName)" }
        $tree = Get-TreeEntries $folder.FullName
        $expectedTrees[$folder.Name] = $tree
        $expectedDigests[$folder.Name] = Get-TreeDigest $tree
    }
    $baselineRoot = $null
    if ($Baseline) {
        $baselinePath = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Baseline)
        Assert-SafeDirectory $baselinePath
        $baselineRoot = Join-Path $baselinePath 'skills'
        Assert-SafeDirectory $baselineRoot
        if (-not [IO.Directory]::Exists($baselineRoot)) { throw "Baseline skills directory missing: $baselineRoot" }
    }
    $agents = if ($Agent -eq 'both') { @('codex', 'claude') } else { @($Agent) }
    $conflicts = 0
    foreach ($selected in $agents) {
        $agentDirectory = if ($selected -eq 'codex') { '.agents' } else { '.claude' }
        $agentRoot = Join-Path $base $agentDirectory
        $destination = Join-Path $agentRoot 'skills'
        $stateRoot = Join-Path $agentRoot '.ui-agent-skills-state'
        Assert-SafeDirectory $base
        Assert-SafeDirectory $agentRoot
        Assert-SafeDirectory $destination
        Assert-SafeDirectory $stateRoot
        if ([IO.Directory]::Exists($stateRoot)) {
            $pending = @(Get-ChildItem -LiteralPath $stateRoot -Force | Where-Object { $_.Name -like '.transaction-*' -or $_.Name -like '.state-*' })
            if ($pending.Count -gt 0) { throw "Interrupted operation; inspect recovery files in $stateRoot before retrying." }
        }
        foreach ($folder in $folders) {
            $target = Join-Path $destination $folder.Name
            $state = Join-Path $stateRoot ($folder.Name + '.sha256')
            try {
                $recorded = Read-State $state
                $actual = $null
                if ($null -ne (Get-ExistingItem $target)) { $actual = Get-SkillDigest $target }
                $wanted = $expectedDigests[$folder.Name]
                if ($null -eq $actual) {
                    if ($Uninstall) {
                        Write-Output "ABSENT $target"
                        if (-not $DryRun -and $null -ne $recorded) { [IO.File]::Delete($state) }
                        continue
                    }
                    $action = 'INSTALL'
                } else {
                    $trusted = $recorded
                    if ($null -eq $trusted) {
                        if ($actual -ceq $wanted) { $trusted = $wanted }
                        elseif ($baselineRoot) {
                            $old = Join-Path $baselineRoot $folder.Name
                            if ($null -ne (Get-ExistingItem $old)) { $trusted = Get-SkillDigest $old }
                        }
                    }
                    if ($actual -cne $trusted -or (-not $Update -and -not $Uninstall -and $actual -cne $wanted)) {
                        Write-Output "SKIP existing (different): $target"
                        $conflicts++
                        continue
                    }
                    if ($Uninstall) { $action = 'UNINSTALL' }
                    elseif ($actual -ceq $wanted) {
                        Write-Output "UNCHANGED $target"
                        if ($null -eq $recorded -and -not $DryRun) { Write-State $state $wanted }
                        continue
                    } else { $action = 'UPDATE' }
                }
                if ($DryRun) { Write-Output "WOULD $action $target" }
                else {
                    Write-Output "$action $target"
                    Invoke-SkillChange $folder.FullName $target $state $expectedTrees[$folder.Name] $wanted $actual $action
                }
            } catch {
                Write-Output "ERROR ${target}: $($_.Exception.Message)"
                $conflicts++
            }
        }
    }
    if ($conflicts -gt 0) {
        Write-Output 'Some skills were preserved or could not be processed. Review conflicts and errors.'
        exit 1
    }
    exit 0
} catch {
    [Console]::Error.WriteLine($_.Exception.Message)
    exit 1
}
