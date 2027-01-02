#!/data/data/com.termux/files/usr/bin/bash
cd "$(dirname "$0")"
flock -w 400 ~/projects/puzzle-1/.tmp/agir.lock flock -w 60 ~/.cache/moto-agir.lock timeout -k 5 100 node "${3:-olc}.mjs" "$1" "$2" > "${3:-olcum}-${2//,/}.txt" 2>&1
