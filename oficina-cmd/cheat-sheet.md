# CMD Cheat Sheet, Oficina SECCO

A cola de bolso da oficina. Guarde, imprima, compartilhe. Dica de ouro: qualquer comando aceita `/?` pra mostrar a própria ajuda (ex.: `dir /?`).

## Navegar

| Comando | O que faz |
|---|---|
| `cd pasta` | Entra numa pasta |
| `cd ..` | Volta uma pasta |
| `cd \` | Vai pra raiz do disco |
| `D:` | Troca pro disco D |
| `dir` | Lista o conteúdo |
| `dir /w` | Lista em colunas (mais enxuto) |
| `tree /f` | Mostra a árvore de pastas e arquivos |
| `cls` | Limpa a tela |

## Arquivos e pastas

| Comando | O que faz |
|---|---|
| `md nome` / `rd nome` | Cria / remove pasta |
| `copy a.txt b.txt` | Copia arquivo |
| `move a.txt pasta\` | Move arquivo |
| `ren a.txt b.txt` | Renomeia |
| `del a.txt` | Apaga (cuidado!) |
| `type a.txt` | Mostra o conteúdo do arquivo |
| `robocopy origem destino /E` | Copia pastas inteiras (robusto) |
| `ren *.jpeg *.jpg` | Renomeia vários de uma vez (curingas `*` e `?`) |

## Rede e sistema

| Comando | O que faz |
|---|---|
| `ipconfig /all` | Toda a configuração de rede (seu IP) |
| `ping site.com` | Testa conexão |
| `tracert site.com` | Mostra o caminho até o site |
| `netstat -ano` | Conexões e portas em uso |
| `tasklist` | Lista processos |
| `taskkill /IM app.exe` | Encerra um processo |
| `systeminfo` | Ficha completa da máquina |
| `where programa` | Onde um programa está instalado |
| `echo texto \| clip` | Copia texto pra área de transferência |

## As "mágicas" pra impressionar

```bat
color 0a                                 :: tela estilo Matrix
title Oficina CMD - SECCO                :: muda o titulo da janela
for /l %i in (1,1,10) do mkdir pasta%i   :: cria 10 pastas num piscar
```

> **Pegadinha do `for`:** digitando direto no CMD use **um** `%` (`%i`). Dentro de um arquivo `.bat` use **dois** `%%` (`%%i`).

## Turbinar o CMD

```bat
winget install Microsoft.WindowsTerminal   :: abas e um terminal moderno
winget install clink                        :: autocompletar + historico + Ctrl+R
winget install Starship.Starship            :: prompt bonito
doskey ll=dir                               :: cria um atalho (alias)
```

## IA no terminal (o futuro)

```bat
copilot -p "achar arquivos maiores que 100MB nesta pasta"
copilot -p "explicar o comando netstat -ano"
```

Você pede a tarefa em português e a Copilot CLI escreve (e até executa) o comando. Pra abrir o modo conversa, é só digitar `copilot`. (Precisa de um plano do GitHub Copilot, tem gratuito. Veja o SETUP.md.)
