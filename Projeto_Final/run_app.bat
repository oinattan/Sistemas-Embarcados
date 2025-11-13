@echo off
REM Ativa o venv e inicia o servidor Flask manualmente (útil para debug)
cd /d "%~dp0\Projeto13_Raspberry_Pi"
if not exist ..\.venv (
  echo Virtualenv nao encontrada na raiz. Execute install_env.bat primeiro.
  pause
  exit /b 1
)
call ..\.venv\Scripts\activate
py -3 app.py
