@echo off
chcp 65001 >nul
title Agente Gemini Basico
cd /d "%~dp0"

if exist ".venv\Scripts\activate.bat" (
    call ".venv\Scripts\activate.bat"
)

python agente_basico.py
pause