@echo off
cd /d "%~dp0"
git pull
call .\.venv\Scripts\activate.bat
pip install -r requirements.txt
call play.bat
pause