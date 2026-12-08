param(
    [switch]$Backup,
    [switch]$Force
)

$ErrorActionPreference = 'Stop'

$RepoDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$TargetPath = Join-Path $HOME 'agent-global-context'

function Get-NormalizedPath {
    param([string]$Path)
    return [System.IO.Path]::GetFullPath($Path).TrimEnd('\', '/')
}

function Resolve-LinkTarget {
    param([string]$LinkPath, [string]$Target)
    if (-not $Target) { return '' }
    if (-not [System.IO.Path]::IsPathRooted($Target)) {
        $Target = Join-Path (Split-Path -Parent $LinkPath) $Target
    }
    return Get-NormalizedPath $Target
}

function Link-Dir {
    param([string]$Src, [string]$Dst)

    if (-not (Test-Path -LiteralPath $Src -PathType Container)) {
        throw "Source directory not found: $Src"
    }
    $BackupDir = Split-Path -Parent $Dst
    $srcNorm = Get-NormalizedPath $Src

    $attrs = $null
    try {
        $attrs = [System.IO.File]::GetAttributes($Dst)
    } catch {
    }

    if ($null -ne $attrs) {
        if ($attrs -band [System.IO.FileAttributes]::ReparsePoint) {
            $item = Get-Item -LiteralPath $Dst -Force -ErrorAction SilentlyContinue
            $target = if ($item) { $item.Target } else { $null }
            if ($target -is [array]) { $target = $target[0] }
            $dstNorm = Resolve-LinkTarget $Dst $target
            if ($dstNorm -and ($dstNorm -ieq $srcNorm)) {
                Write-Host "[OK] Already linked: $Dst -> $Src"
                return
            }
            if ($Force) {
                if ($attrs -band [System.IO.FileAttributes]::Directory) {
                    [System.IO.Directory]::Delete($Dst)
                } else {
                    [System.IO.File]::Delete($Dst)
                }
            } else {
                throw "$Dst is already a link pointing to '$target' (use -Force to replace)."
            }
        } else {
            if ($Backup) {
                $ts = Get-Date -Format 'yyyyMMdd-HHmmss'
                New-Item -ItemType Directory -Path $BackupDir -Force | Out-Null
                $backupPath = Join-Path $BackupDir "$(Split-Path -Leaf $Dst).backup.$ts"
                Move-Item -LiteralPath $Dst -Destination $backupPath
                Write-Host "[BACKUP] Moved existing $Dst -> $backupPath"
            } else {
                throw "$Dst already exists and is not a link. Inspect/merge local changes first, or re-run with -Backup."
            }
        }
    }

    New-Item -ItemType Directory -Path (Split-Path -Parent $Dst) -Force | Out-Null
    New-Item -ItemType Junction -Path $Dst -Target $Src | Out-Null
    Write-Host "[LINKED] $Dst -> $Src"
}

try {
    Link-Dir $RepoDir $TargetPath
} catch {
    [Console]::Error.WriteLine("[ERROR] $($_.Exception.Message)")
    exit 1
}
