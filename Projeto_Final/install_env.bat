@echo off
REM Cria virtualenv na raiz e instala dependências
cd /d "%~dp0"
py -3 -m venv .venv
call .venv\Scripts\activate
py -3 -m pip install --upgrade pip
py -3 -m pip install -r requirements.txt
echo.
echo Ambiente criado e dependências instaladas.
pause
