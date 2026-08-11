# Oficina "CMD para Desenvolvedores" no Rec'n'Play

Materiais da oficina apresentada por **Sergio (Secco)** e **Lemos** (SECCO).

Do "medo daquela tela preta" ao terminal de 2026 que conversa com IA. Aqui estão os scripts, a cola de comandos e o passo a passo de tudo que rodamos ao vivo.

> **A ideia:** uma viagem em três atos. **Desmistificar** (o CMD não morde), **turbinar** (deixar ele bonito e automatizado) e **conversar** (pedir em português e a IA escreve o comando).
>
> *"O terminal não é o passado da programação. É o futuro dela."*

## O que tem aqui

- **[cheat-sheet.md](cheat-sheet.md):** a cola com os comandos essenciais (é o que o QR code aponta).
- **[SETUP.md](SETUP.md):** como instalar as ferramentas modernas (Windows Terminal, Clink, Starship, GitHub Copilot CLI).
- **[demos/roteiro-demos.md](demos/roteiro-demos.md):** passo a passo de cada demonstração (o que digitar, o que a plateia vê e o plano B).
- **scripts/:** os arquivos `.bat` prontos pra usar e testar.

## Os scripts

| Script | O que faz |
|---|---|
| `scripts/organiza.bat` | Organiza a pasta atual, jogando arquivos em Imagens/ e Documentos/ por tipo. |
| `scripts/novo-projeto.bat` | Cria a estrutura de um projeto novo (src, docs, testes, README, .gitignore). |
| `scripts/backup.bat` | Faz backup de uma pasta inteira com `robocopy`. |
| `scripts/criar-bagunca.bat` | Gera ~30 arquivos bagunçados pra montar o cenário do desafio GUI vs CMD. |

**Como testar um script:** abra o CMD na pasta `scripts`, digite o nome do arquivo (ex.: `organiza.bat`) e aperte Enter. Ou dê dois cliques nele.

## Como usar no palco (resumo)

1. Rode `criar-bagunca.bat` antes de começar pra ter a pasta desorganizada pronta.
2. No desafio, um voluntário organiza no mouse enquanto o terminal faz num comando (`organiza.bat` ou `move`/`ren` ao vivo).
3. Feche mostrando o `gh copilot suggest` escrevendo comandos a partir de pedidos em português.

O roteiro completo está em [demos/roteiro-demos.md](demos/roteiro-demos.md).

Para publicar no GitHub, veja o README na raiz do repositório `secco-rolerecnplay`.
