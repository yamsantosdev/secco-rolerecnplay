# secco-rolerecnplay

Materiais das oficinas da **SECCO** no **Rec'n'Play 2026**, apresentadas por **Sergio (Secco)** e **Lemos**.

Este repositório reúne as duas oficinas num lugar só:

- **[oficina-cmd/](oficina-cmd/):** CMD para Desenvolvedores. Do medo da tela preta ao terminal com IA. Scripts `.bat`, cola de comandos e roteiro dos demos.
- **[oficina-python/](oficina-python/):** Python para Automações e Integrações. Automação de emissão de NF com Selenium, integração de CEP via API e planilhas com pandas.

Cada pasta tem seu próprio README com os detalhes.

> *"LIVE CLEAN. LIVE SECCO."*

## Como subir no GitHub

Crie um repositório vazio em github.com/new com o nome `secco-rolerecnplay` e, dentro desta pasta, rode:

```bat
git init
git add .
git commit -m "Materiais das oficinas SECCO no Rec'n'Play"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/secco-rolerecnplay.git
git push -u origin main
```

Ou, com o GitHub CLI, num comando só:

```bat
git init && git add . && git commit -m "Materiais das oficinas SECCO no Rec'n'Play"
gh repo create secco-rolerecnplay --public --source=. --push
```

Sem terminal? Use o GitHub Desktop (File, Add Local Repository, aponte pra esta pasta e Publish).

## Estrutura

```
secco-rolerecnplay/
├── oficina-cmd/       (oficina de CMD para Desenvolvedores)
├── oficina-python/    (oficina de Python para Automações)
└── README.md
```

Feito com carinho pela SECCO para o Rec'n'Play.
