
@echo off
chcp 65001 >nul
title Agente Gemini Basico
cd /d "%~dp0"

set "PYTHON=C:\Users\user\AppData\Local\Programs\Python\Python314\python.exe"

if exist ".venv\Scripts\activate.bat" (
    call ".venv\Scripts\activate.bat"
)

"%PYTHON%" agente_basico.py

pause
