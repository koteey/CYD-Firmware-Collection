@echo off
cd /d "%~dp0server"
python -X utf8 server.py --toggle
if errorlevel 1 pause
