@echo off
REM ============================================================
REM  backup.bat - Copia uma pasta inteira para outro lugar
REM  Oficina "CMD para Desenvolvedores" - SECCO
REM  Uso: backup.bat "C:\origem" "D:\destino"
REM       (ou rode sem argumentos que ele pergunta)
REM ============================================================

set "origem=%~1"
set "destino=%~2"

if "%origem%"==""  set /p origem=Pasta de origem:
if "%destino%"=="" set /p destino=Pasta de destino:

echo.
echo Fazendo backup de "%origem%" para "%destino%"...
robocopy "%origem%" "%destino%" /E

echo.
echo Backup concluido!
pause
