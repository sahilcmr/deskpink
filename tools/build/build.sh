#!/bin/sh
# Rebuilds every page of deskpink.com. Needs: pip install beautifulsoup4 playwright && playwright install chromium
set -e
cd "$(dirname "$0")"
python3 gen.py
python3 guides.py
cp registry.json ../pages.json
python3 og.py
python3 ../arabize.py | tail -1
python3 seo_files.py
