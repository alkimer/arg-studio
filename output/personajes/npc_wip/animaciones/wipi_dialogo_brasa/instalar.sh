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

if ! mode="$("$unity_cli" command --project-path "$project" script eval --code 'return UnityEditor.EditorApplication.isPlayingOrWillChangePlaymode ? "PLAYING" : "EDIT";' --result-only)"; then
    printf '%s\n' "$mode" >&2
    exit 1
fi
if [[ "$mode" != '"EDIT"' ]]; then
    printf 'Unity tiene que estar en Edit Mode para instalar Brasa.\n' >&2
    exit 1
fi

mkdir -p "$hud/DialogoBrasa" "$hud/Editor"
cp "$source_dir/BrasaCiclo.png" "$source_dir/BrasaDisolucion.png" "$hud/DialogoBrasa/"
cp "$source_dir/InstalarWipiBrasa.cs" "$hud/Editor/"

"$unity_cli" recompile --project-path "$project"
"$unity_cli" command --project-path "$project" script eval --code 'return UnityEditor.EditorApplication.ExecuteMenuItem("Tools/ARG/Instalar diálogo Brasa de Wipi");'

prefab="$hud/DialogoBrasa/SubtitlesWipiBrasa.prefab"
manager="$project/Assets/ARG2026/Managers/ARG2026_MenuManager.asset"
if [[ ! -f "$prefab" || ! -f "$prefab.meta" ]] ||
    ! prefab_guid="$(awk '$1 == "guid:" { print $2; exit }' "$prefab.meta")" ||
    [[ -z "$prefab_guid" ]] ||
    ! awk -v guid="$prefab_guid" '
        /^--- / { wipi = canvas = 0 }
        /^  canvas: / { canvas = index($0, "guid: " guid ",") > 0 }
        /^  title: SubtitlesWipi$/ { wipi = 1 }
        /^  backgroundTexture: \{fileID: 0\}$/ && wipi && canvas { found = 1 }
        END { exit !found }
    ' "$manager"; then
    printf 'Unity todavía no guardó el prefab y el enlace de SubtitlesWipi. Revisá la consola del editor.\n' >&2
    exit 1
fi
printf 'Brasa instalada. SubtitlesWipi apunta al prefab nuevo.\n'
