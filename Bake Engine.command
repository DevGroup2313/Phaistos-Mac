#!/bin/bash
# INGENIUM  |  Copyright (c) 2026 Yannie D. Forest. All rights reserved.
# NO LICENCE IS GRANTED. See LICENCE.txt.
#
# Bakes the wllama engine into phaistos.html on its own, without building the
# whole app. Use this to get a working engine quickly and check it in Safari
# before you build. Once baked, the engine is permanent in that phaistos.html.

cd "$(dirname "$0")" || exit 1

echo "Phaistos: baking the local engine into phaistos.html"
echo "----------------------------------------------------"

if ! command -v python3 >/dev/null 2>&1; then
  echo "Python 3 was not found. Install it from https://www.python.org/downloads/"
  echo "then run this again."
  read -r -p "Press Return to close." _ || true
  exit 1
fi

if [ ! -f "phaistos.html" ]; then
  echo "phaistos.html is not in this folder. Keep this script beside it."
  read -r -p "Press Return to close." _ || true
  exit 1
fi

python3 bake_engine.py phaistos.html compat

echo
echo "----------------------------------------------------"
echo "Next: double-click phaistos.html to open it in your browser, go to the"
echo "Models page, and check that the engine shows as present. If it does, the"
echo "engine is baked in for good. Build the app whenever you like; it will"
echo "carry this same engine. From then on you only add your model files."
echo
read -r -p "Press Return to close." _ || true
