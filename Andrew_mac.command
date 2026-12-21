#!/bin/bash
# Mac version of Andrew.bat
# Double-click this file in Finder to run it.

# Move to the folder this script is in (same as cd /d "%~dp0")
cd "$(cd "$(dirname "$0")" && pwd)" || exit 1

# Get the latest version of the game
git pull

# Create the virtual environment if it doesn't exist yet
if [ ! -d ".venv" ]; then
    python3 -m venv .venv
fi

# Activate it (Mac uses bin/ where Windows uses Scripts/)
source .venv/bin/activate

# Install/update the libraries the game needs, every run
pip install -r requirements.txt

# Run the game (this is what play.bat does)
./.venv/bin/python main.py

# Keep the window open so you can read any errors (same as pause)
read -n 1 -s -r -p "Press any key to continue . . ."
echo
