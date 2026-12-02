
@echo off
chcp 65001 > nul
color 0D
title FALLENCODE - Agente Gemini

cd /d "%~dp0"

echo.
echo ==========================================
echo     💜💜 AGENTE GEMINI FALLENCODE 💜💜
echo ==========================================
echo.

call ".venv\Scripts\activate.bat"

python agente.py

echo.
echo El agente ha finalizado.
pause
