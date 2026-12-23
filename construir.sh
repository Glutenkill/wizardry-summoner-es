#!/bin/bash
# Necesita: Python 3, binutils-arm-none-eabi y tu ROM japonesa Rev 1 en rom/
set -e
cd "$(dirname "$0")"; mkdir -p build
python3 tools/extrae.py > /dev/null
python3 tools/lee.py
python3 tools/construye.py
python3 tools/parche.py wizardry-summoner-es-beta1.bps
