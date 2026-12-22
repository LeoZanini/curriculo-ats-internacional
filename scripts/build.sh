#!/usr/bin/env bash
# Compila o curriculo e roda a checagem ATS.
#   bash scripts/build.sh            (usa resume.tex)
#   bash scripts/build.sh outro.tex
set -uo pipefail
cd "$(dirname "$0")/.."
FILE="${1:-resume.tex}"
[[ -f "$FILE" ]] || { echo "Nao achei $FILE"; exit 2; }

echo "Compilando $FILE..."
if ! tectonic "$FILE"; then
  echo; echo "ERRO DE COMPILACAO. Copie as mensagens acima e cole na IA pedindo para corrigir o .tex."
  exit 1
fi

PY=python3
[[ -x .venv/bin/python ]] && PY=.venv/bin/python
"$PY" scripts/check_ats.py "${FILE%.tex}.pdf" "$FILE"
