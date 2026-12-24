@echo off
cd /d "%~dp0"
chcp 65001 >nul
title CYD Browser 3.1
python -X utf8 server.py
if errorlevel 1 pause
