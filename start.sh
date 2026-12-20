#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
cd "$(dirname "$0")"

if [ ! -x ".venv/bin/mitmdump" ]; then
  echo "Falta instalar. Ejecuta primero: bash install.sh"
  exit 1
fi

PORT="${1:-8080}"
case "$PORT" in
  ''|*[!0-9]*) echo "Puerto inválido: $PORT"; exit 2 ;;
esac
if [ "$PORT" -lt 1 ] || [ "$PORT" -gt 65535 ]; then
  echo "El puerto debe estar entre 1 y 65535."
  exit 2
fi

mkdir -p data
echo "Proxy HTTPS escuchando en 0.0.0.0:$PORT"
echo "La CA se creará en ~/.mitmproxy/ al iniciar por primera vez."
echo "Detén con Ctrl+C."
exec .venv/bin/mitmdump --listen-host 0.0.0.0 --listen-port "$PORT" --set block_global=false
