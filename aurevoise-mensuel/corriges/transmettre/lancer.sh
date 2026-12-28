#!/bin/sh
# Lance le rapport sans personne devant l'écran : sh lancer.sh dernier
cd "$(dirname "$0")" || exit 1
PATH="$HOME/.local/bin:$PATH"
echo "=== $(date '+%d/%m/%Y %H:%M') ===" >> journal.txt
uv run rapport.py "$1" >> journal.txt 2>&1
