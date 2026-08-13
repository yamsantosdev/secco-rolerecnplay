@echo off
REM ============================================================
REM  criar-bagunca.bat - Gera ~30 arquivos baguncados
REM  Use ANTES do desafio "GUI vs CMD" para ter o cenario.
REM  Depois rode o organiza.bat (ou os comandos ao vivo).
REM  Oficina "CMD para Desenvolvedores" - SECCO
REM ============================================================

echo Criando arquivos de teste na pasta "bagunca"...

mkdir bagunca 2>nul
cd bagunca

for /l %%i in (1,1,10) do echo arquivo de teste> foto%%i.jpeg
for /l %%i in (1,1,8)  do echo arquivo de teste> imagem%%i.png
for /l %%i in (1,1,7)  do echo arquivo de teste> documento%%i.pdf
for /l %%i in (1,1,5)  do echo arquivo de teste> texto%%i.txt

echo.
echo Pronto! 30 arquivos criados na pasta "bagunca".
echo Agora entre nela (cd bagunca) e rode o organiza.bat.
pause
