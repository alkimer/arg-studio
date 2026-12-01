#!/usr/bin/env bash
set -euo pipefail

source_dir="$(cd "$(dirname "$0")" && pwd)"
project="${1:-$HOME/UnityProjects/ARG2026}"
unity_cli="${WIPI_UNITY_CLI:-/Applications/Unity Hub.app/Contents/Resources/unity}"
hud="$project/Assets/ARG2026/UI/WipiHUD"

if [[ ! -f "$hud/WipiHUD.prefab" ]]; then
    printf 'No está el prefab de Wipi en el proyecto %s\n' "$project" >&2
    exit 1
fi

mkdir -p "$hud/DialogoBrasa" "$hud/Editor"
cp "$source_dir/BrasaCiclo.png" "$source_dir/BrasaDisolucion.png" "$hud/DialogoBrasa/"
cp "$source_dir/InstalarWipiBrasa.cs" "$hud/Editor/"

"$unity_cli" recompile --project-path "$project"
"$unity_cli" command --project-path "$project" script eval --code 'return UnityEditor.EditorApplication.ExecuteMenuItem("Tools/ARG/Instalar diálogo Brasa de Wipi");'

if [[ ! -f "$hud/DialogoBrasa/SubtitlesWipiBrasa.prefab" ]] ||
    ! sed -n '/^  title: SubtitlesWipi$/,+30p' "$project/Assets/ARG2026/Managers/ARG2026_MenuManager.asset" |
        rg -q '^  backgroundTexture: \{fileID: 0\}'; then
    printf 'Unity todavía no guardó el prefab y el enlace de SubtitlesWipi. Revisá la consola del editor.\n' >&2
    exit 1
fi
