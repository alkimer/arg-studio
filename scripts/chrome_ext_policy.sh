#!/bin/bash
# Diagnostica —y opcionalmente modifica— la politica de extensiones de Chrome
# de esta Mac: /Library/Preferences/com.google.Chrome.plist
#
#   ./scripts/chrome_ext_policy.sh                      -> solo mira, no toca nada
#   sudo ./scripts/chrome_ext_policy.sh --permitir ID   -> agrega UN id a la allowlist
#   sudo ./scripts/chrome_ext_policy.sh --restaurar     -> vuelve al ultimo backup
#
# Hace un backup con fecha antes de cualquier cambio.

set -euo pipefail
PLIST="/Library/Preferences/com.google.Chrome.plist"
MANAGED="/Library/Managed Preferences/com.google.Chrome.plist"
BK_DIR="$HOME/.chrome_policy_backups"

diagnostico() {
  echo "== De donde sale la politica =="
  if [ -f "$MANAGED" ]; then
    echo "🔴 HAY una politica administrada por MDM en:"
    echo "   $MANAGED"
    echo "   Eso lo empuja quien administra el equipo. Editar el otro archivo NO alcanza:"
    echo "   la configuracion se vuelve a aplicar sola. Esto se pide a quien administre la Mac."
  else
    echo "🟢 No hay politica en /Library/Managed Preferences/ — no parece haber un MDM activo."
  fi
  [ -f "$PLIST" ] || { echo "No existe $PLIST: no hay politica local."; return; }
  echo
  echo "== Politica local: $PLIST =="
  ls -l "$PLIST"
  echo
  echo "-- installation_mode global --"
  /usr/libexec/PlistBuddy -c "Print :ExtensionSettings:*:installation_mode" "$PLIST" 2>/dev/null \
    || echo "(sin regla global)"
  echo
  echo "-- cuantas extensiones permitidas --"
  /usr/bin/plutil -p "$PLIST" | grep -c 'installation_mode" => "allowed"' || true
  echo
  echo "-- blocklist explicita --"
  /usr/libexec/PlistBuddy -c "Print :ExtensionInstallBlocklist" "$PLIST" 2>/dev/null || echo "(vacia)"
  echo
  echo "-- forzadas a instalar --"
  /usr/libexec/PlistBuddy -c "Print :ExtensionInstallForcelist" "$PLIST" 2>/dev/null || echo "(vacia)"
  echo
  echo "📌 Para ver como lo esta leyendo Chrome ahora mismo: abri  chrome://policy"
}

permitir() {
  local ID="$1"
  [[ "$ID" =~ ^[a-p]{32}$ ]] || { echo "Eso no parece un id de extension (32 letras a-p): $ID"; exit 1; }
  [ "$(id -u)" -eq 0 ] || { echo "Hace falta sudo para escribir $PLIST"; exit 1; }
  [ -f "$MANAGED" ] && echo "⚠️  Ojo: hay politica de MDM. Este cambio puede revertirse solo."

  mkdir -p "$BK_DIR"
  local BK="$BK_DIR/com.google.Chrome.$(date +%Y%m%d-%H%M%S).plist"
  cp "$PLIST" "$BK"
  echo "backup → $BK"

  /usr/libexec/PlistBuddy -c "Delete :ExtensionSettings:$ID" "$PLIST" 2>/dev/null || true
  /usr/libexec/PlistBuddy -c "Add :ExtensionSettings:$ID dict" "$PLIST"
  /usr/libexec/PlistBuddy -c "Add :ExtensionSettings:$ID:installation_mode string allowed" "$PLIST"

  # si estaba en la blocklist explicita, sacarlo de ahi tambien
  local i=0
  while v=$(/usr/libexec/PlistBuddy -c "Print :ExtensionInstallBlocklist:$i" "$PLIST" 2>/dev/null); do
    if [ "$v" = "$ID" ]; then
      /usr/libexec/PlistBuddy -c "Delete :ExtensionInstallBlocklist:$i" "$PLIST"
      echo "sacado de ExtensionInstallBlocklist"
      continue
    fi
    i=$((i+1))
  done

  echo "✅ $ID permitido."
  echo "   Reinicia Chrome del todo (Cmd+Q, no solo cerrar la ventana) y mira chrome://policy."
}

restaurar() {
  [ "$(id -u)" -eq 0 ] || { echo "Hace falta sudo"; exit 1; }
  local BK
  BK=$(ls -t "$BK_DIR"/com.google.Chrome.*.plist 2>/dev/null | head -1) || true
  [ -n "${BK:-}" ] || { echo "No hay backups en $BK_DIR"; exit 1; }
  cp "$BK" "$PLIST"
  echo "restaurado desde $BK"
}

case "${1:-}" in
  --permitir)  permitir "${2:?falta el id de la extension}" ;;
  --restaurar) restaurar ;;
  ""|--ver)    diagnostico ;;
  *) echo "Uso: $0 [--ver] | sudo $0 --permitir <id> | sudo $0 --restaurar"; exit 1 ;;
esac
