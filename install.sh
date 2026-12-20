#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
cd "$(dirname "$0")"

if ! command -v pkg >/dev/null 2>&1; then
  echo "Este instalador está pensado para Termux en Android."
  exit 1
fi

pkg update -y
pkg install -y python openssl libffi clang rust make
python -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip wheel
python -m pip install -r requirements.txt
mkdir -p data
echo
echo "Instalación terminada."
echo "Inicia con: bash start.sh"
