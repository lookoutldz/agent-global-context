#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET_ROOT="${HOME}"
TARGET_PATH="${TARGET_ROOT}/agent-global-context"
BACKUP=false
FORCE=false

usage() {
  cat <<'EOF'
Usage: ./install.sh [--backup] [--force]

Link this repository into $HOME:
  ~/agent-global-context -> <repo>

Options:
  --backup   Move an existing non-symlink target to <target>.backup.<timestamp> before linking.
  --force    Replace an existing symlink that points elsewhere.
  -h, --help Show this help message.
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --backup) BACKUP=true; shift ;;
    --force)  FORCE=true;  shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $1" >&2; usage >&2; exit 2 ;;
  esac
done

is_windows_bash() {
  case "$(uname -s)" in
    MINGW*|MSYS*|CYGWIN*) return 0 ;;
    *) return 1 ;;
  esac
}

resolve_path() {
  local p="$1"
  if command -v realpath >/dev/null 2>&1; then
    realpath "$p" 2>/dev/null || return 1
  elif command -v python3 >/dev/null 2>&1; then
    python3 -c 'import os,sys; print(os.path.realpath(sys.argv[1]))' "$p" 2>/dev/null || return 1
  else
    (cd "$p" 2>/dev/null && pwd -P) || return 1
  fi
}

win_normalize_path() {
  local win_p="$1"
  WIN_P="$win_p" powershell.exe -NoProfile -Command '
    [System.IO.Path]::GetFullPath($env:WIN_P).TrimEnd("\", "/").ToLowerInvariant()
  ' 2>/dev/null | tr -d '\r'
}

win_is_link() {
  local win_dst="$1"
  WIN_DST="$win_dst" powershell.exe -NoProfile -Command '
    try {
      $a = [System.IO.File]::GetAttributes($env:WIN_DST)
      if ($a -band [System.IO.FileAttributes]::ReparsePoint) { exit 0 }
      exit 1
    } catch { exit 1 }
  ' >/dev/null 2>&1
}

win_link_target_norm() {
  local win_dst="$1"
  WIN_DST="$win_dst" powershell.exe -NoProfile -Command '
    $item = Get-Item -LiteralPath $env:WIN_DST -Force -ErrorAction SilentlyContinue
    if (-not $item) { exit 1 }
    $t = $item.Target
    if ($t -is [array]) { $t = $t[0] }
    if (-not $t) { exit 1 }
    if (-not [System.IO.Path]::IsPathRooted($t)) {
      $t = Join-Path (Split-Path -Parent $env:WIN_DST) $t
    }
    [System.IO.Path]::GetFullPath($t).TrimEnd("\", "/").ToLowerInvariant()
  ' 2>/dev/null | tr -d '\r'
}

win_remove_link() {
  local win_dst="$1"
  WIN_DST="$win_dst" powershell.exe -NoProfile -Command '
    $a = [System.IO.File]::GetAttributes($env:WIN_DST)
    if (-not ($a -band [System.IO.FileAttributes]::ReparsePoint)) {
      throw "Target is not a reparse point: $env:WIN_DST"
    }
    if ($a -band [System.IO.FileAttributes]::Directory) {
      [System.IO.Directory]::Delete($env:WIN_DST)
    } else {
      [System.IO.File]::Delete($env:WIN_DST)
    }
  ' >/dev/null
}

link_dir() {
  local src="$1"
  local dst="$2"
  local backup_dir
  backup_dir="$(dirname "$dst")"

  if [[ ! -d "$src" ]]; then
    echo "[ERROR] Source directory not found: $src" >&2
    return 1
  fi

  local win_src="" win_dst="" src_real="" dst_real="" is_existing_link=false
  if is_windows_bash; then
    win_src="$(cygpath -w "$src")" || return 1
    win_dst="$(cygpath -w "$dst")" || return 1
    src_real="$(win_normalize_path "$win_src")" || { echo "[ERROR] Cannot resolve $src" >&2; return 1; }
    if win_is_link "$win_dst"; then
      is_existing_link=true
      dst_real="$(win_link_target_norm "$win_dst" || true)"
    fi
  else
    src_real="$(resolve_path "$src")" || { echo "[ERROR] Cannot resolve $src" >&2; return 1; }
    if [[ -L "$dst" ]]; then
      is_existing_link=true
      dst_real="$(resolve_path "$dst" || true)"
    fi
  fi

  if [[ "$is_existing_link" == "true" ]]; then
    if [[ -n "$dst_real" && "$dst_real" == "$src_real" ]]; then
      echo "[OK] Already linked: $dst -> $src"
      return 0
    fi
    if [[ "$FORCE" == "true" ]]; then
      if is_windows_bash; then
        win_remove_link "$win_dst" || return 1
      else
        rm "$dst" || return 1
      fi
    else
      echo "[ERROR] $dst is already a symlink pointing to ${dst_real:-<broken>} (use --force to replace)." >&2
      return 1
    fi
  elif [[ -e "$dst" ]]; then
    if [[ "$BACKUP" == "true" ]]; then
      local ts backup_path
      ts="$(date +%Y%m%d-%H%M%S)"
      backup_path="${backup_dir}/$(basename "$dst").backup.${ts}"
      mkdir -p "$backup_dir" || return 1
      mv "$dst" "$backup_path" || return 1
      echo "[BACKUP] Moved existing $dst -> $backup_path"
    else
      echo "[ERROR] $dst already exists and is not a symlink." >&2
      echo "        Inspect or merge local changes first, or re-run with --backup." >&2
      return 1
    fi
  fi

  mkdir -p "$(dirname "$dst")" || return 1

  if is_windows_bash; then
    MSYS_NO_PATHCONV=1 cmd.exe /c mklink /J "$win_dst" "$win_src" >/dev/null || return 1
  else
    ln -s "$src" "$dst" || return 1
  fi
  echo "[LINKED] $dst -> $src"
}

link_dir "${SCRIPT_DIR}" "${TARGET_PATH}"
