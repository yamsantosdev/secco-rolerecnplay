@echo off
REM ============================================================
REM  novo-projeto.bat - Cria a estrutura de um projeto novo
REM  Oficina "CMD para Desenvolvedores" - SECCO
REM ============================================================

set /p nome=Nome do projeto:

if "%nome%"=="" (
    echo Nome vazio. Abortando.
    pause
    exit /b
)

mkdir "%nome%"
cd "%nome%"
mkdir src
mkdir docs
mkdir testes

echo # %nome% > README.md
echo node_modules/> .gitignore

echo.
echo Projeto "%nome%" criado com src, docs, testes, README.md e .gitignore.
pause
