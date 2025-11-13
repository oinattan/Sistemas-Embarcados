@echo off
REM Script helper para inicializar um repositório Git e subir para um remoto no Windows
REM Uso: execute na pasta d:\UNIC\Sistemas Embarcados\Projeto_Final (onde está este script)

echo ==================================================
echo Git setup helper - Projeto_Final
echo ==================================================

set /p GIT_NAME="Nome (user.name) [leave empty to skip]: "
if not "%GIT_NAME%"=="" (
    git config --global user.name "%GIT_NAME%"
)

set /p GIT_EMAIL="Email (user.email) [leave empty to skip]: "
if not "%GIT_EMAIL%"=="" (
    git config --global user.email "%GIT_EMAIL%"
)

if not exist .git (
    echo Inicializando repositório git...
    git init
) else (
    echo Repositório git já inicializado.
)

echo Adicionando arquivos e criando commit inicial...
git add .
set /p COMMIT_MSG="Mensagem do commit [padrão: 'Initial commit']: "
if "%COMMIT_MSG%"=="" (
    git commit -m "Initial commit"
) else (
    git commit -m "%COMMIT_MSG%"
)

echo Se desejar adicionar um remoto (por exemplo GitHub), informe a URL agora.
set /p REMOTE_URL="Remote URL (ex: https://github.com/username/repo.git) [enter para pular]: "
if not "%REMOTE_URL%"=="" (
    git remote add origin %REMOTE_URL%
    echo Remoto 'origin' adicionado.
    set /p BRANCH="Nome da branch para push [padrão: main]: "
    if "%BRANCH%"=="" (
        set BRANCH=main
    )
    echo Fazendo push para %REMOTE_URL% (branch %BRANCH%)...
    git push -u origin %BRANCH%
) else (
    echo Pulando adição de remoto.
)

echo Concluído.
pause
