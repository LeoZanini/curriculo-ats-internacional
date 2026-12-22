#!/usr/bin/env bash
# Instalador para macOS e Linux. Rode na pasta do repo:  bash scripts/install.sh
set -euo pipefail
cd "$(dirname "$0")/.."

echo; echo "[1/3] Tectonic (compilador LaTeX)"
if command -v tectonic >/dev/null 2>&1; then
  echo "  Ja instalado: $(tectonic --version)"
elif [[ "$(uname)" == "Darwin" ]] && command -v brew >/dev/null 2>&1; then
  brew install tectonic
else
  mkdir -p "$HOME/.local/bin"
  (cd "$HOME/.local/bin" && curl --proto '=https' --tlsv1.2 -fsSL https://drop-sh.fullyjustified.net | sh)
  export PATH="$HOME/.local/bin:$PATH"
  for rc in "$HOME/.bashrc" "$HOME/.zshrc"; do
    [[ -f "$rc" ]] && ! grep -q '.local/bin' "$rc" && echo 'export PATH="$HOME/.local/bin:$PATH"' >> "$rc"
  done
  echo "  Instalado: $(tectonic --version)"
fi

echo; echo "[2/3] Python"
if ! command -v python3 >/dev/null 2>&1; then
  echo "  Python 3 nao encontrado. Instale com:"
  echo "    macOS:  brew install python"
  echo "    Ubuntu/Debian:  sudo apt install python3 python3-venv"
  exit 1
fi
echo "  Usando: $(python3 --version)"

echo; echo "[3/3] Ambiente do checador ATS (.venv + pypdf)"
[[ -x .venv/bin/python ]] || python3 -m venv .venv
.venv/bin/python -m pip install --quiet --upgrade pip
.venv/bin/python -m pip install --quiet -r requirements.txt
echo "  pypdf instalado."

echo; echo "Tudo pronto. Teste com:  bash scripts/build.sh examples/example-resume.tex"; echo
