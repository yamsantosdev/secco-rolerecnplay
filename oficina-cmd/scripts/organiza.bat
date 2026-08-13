@echo off
REM ============================================================
REM  organiza.bat - Organiza a pasta atual por tipo de arquivo
REM  Oficina "CMD para Desenvolvedores" - SECCO
REM  Uso: coloque este .bat dentro da pasta baguncada e rode.
REM ============================================================

echo Organizando a pasta atual...

mkdir Imagens 2>nul
mkdir Documentos 2>nul

move /Y *.jpg  Imagens    >nul 2>nul
move /Y *.jpeg Imagens    >nul 2>nul
move /Y *.png  Imagens    >nul 2>nul
move /Y *.gif  Imagens    >nul 2>nul

move /Y *.pdf  Documentos >nul 2>nul
move /Y *.docx Documentos >nul 2>nul
move /Y *.txt  Documentos >nul 2>nul

echo.
echo Pronto! Arquivos organizados em Imagens e Documentos.
pause
