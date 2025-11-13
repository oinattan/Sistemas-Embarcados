@echo off
REM Ativa o venv e inicia a GUI (main.py)
cd /d "%~dp0"
if not exist .venv (
  echo Virtualenv nao encontrada. Execute install_env.bat primeiro.
  pause
  exit /b 1
)
call .venv\Scripts\activate
py -3 main.py
