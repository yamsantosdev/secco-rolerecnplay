# SETUP, Ferramentas da oficina

Guia rápido pra deixar a máquina do palco pronta. Tudo via `winget`, que já vem no Windows 10/11. Rode o CMD (ou o PowerShell) e cole os comandos.

## 1. Windows Terminal (abas e um terminal decente)

```bat
winget install Microsoft.WindowsTerminal
```

Depois de instalar, abra o "Windows Terminal" e aumente a fonte para **20-24pt** (Configurações → Perfil → Aparência) e use um tema de alto contraste. Isso é essencial pra plateia enxergar.

## 2. Clink (turbina o cmd.exe)

```bat
winget install clink
```

Dá ao CMD autocompletar de verdade, histórico que sobrevive entre sessões e busca com `Ctrl+R` (igual ao Linux). Depois de instalado, ele passa a rodar junto com o CMD automaticamente.

## 3. Starship (prompt bonito), opcional

```bat
winget install Starship.Starship
```

Deixa o prompt colorido e cheio de informação (pasta, branch do git, etc.). Requer uma fonte "Nerd Font" pra mostrar os ícones, se não quiser complicar, pode pular na hora do palco.

## 4. GitHub Copilot CLI (a estrela do Ato 3)

A Copilot CLI agora é uma ferramenta própria (não é mais uma extensão do gh antigo). Instale assim:

```bat
winget install GitHub.Copilot
```

Feche e reabra o terminal. Depois abra a ferramenta e faça login:

```bat
copilot
```

Dentro da sessão, digite `/login` e siga o navegador pra autenticar, e confirme que confia na pasta.

Teste (modo rápido, sem abrir a sessão inteira):

```bat
copilot -p "listar os 5 maiores arquivos da pasta atual"
copilot -p "explicar o comando ipconfig /flushdns"
```

Pra sair da sessão interativa: Ctrl+C.

> **Importante:** a Copilot CLI funciona com qualquer plano do GitHub Copilot, inclusive o gratuito. Se der erro de acesso, ative um plano em github.com/settings/copilot. Confirme que está funcionando com bastante antecedência, e tenha uma gravação de tela de reserva caso o Wi-Fi do evento falhe.

## Checklist final de setup

- [ ] Windows Terminal com fonte grande e tema de alto contraste
- [ ] Clink instalado (teste o `Ctrl+R` no CMD)
- [ ] Copilot CLI logado (rode `copilot` e faça `/login`)
- [ ] `copilot -p "..."` respondendo
- [ ] Notificações do Windows desligadas (Foco/Não perturbe)
- [ ] Área de trabalho limpa
- [ ] Gravações de reserva das demos que usam internet
