# Oficina "Python para Automações e Integrações" no Rec'n'Play

Conectando sistemas com poucas linhas de código. Materiais da oficina por **Sergio (Secco)** e **Lemos** (SECCO).

A ideia é mostrar, com exemplos reais, que dá pra resolver tarefas chatas do dia a dia sem construir nenhuma aplicação web, só Python e poucas linhas.

## A escada de automação (o fio condutor)

1. **Arquivo:** o Python lê uma planilha de clientes (pandas).
2. **API:** a partir de um CEP, ele busca endereço, bairro, cidade e UF numa API gratuita (ViaCEP).
3. **Navegador:** ele preenche e emite a nota fiscal sozinho, na tela, com o navegador se mexendo (Selenium).

O projeto junta os três num fluxo só: **`scripts/emitir_nf_com_cep.py`**.

## O que tem aqui

```
oficina-python/
├── oficina-python-secco.ipynb  (notebook pra apresentar, célula por célula)
├── dados/
│   ├── login.html           (sistema de NF de mentira, roda local, sem internet)
│   ├── NotasEmitir.xlsx      (planilha com os dados completos)
│   └── clientes_cep.xlsx     (planilha só com CEP, o endereço vem da API)
├── scripts/
│   ├── cep_api.py            (Demo 1: um CEP vira endereço, API, 4 linhas)
│   ├── emitir_nf.py          (Demo 2: preenche a NF a partir da planilha, Selenium)
│   └── emitir_nf_com_cep.py  (Demo 3, o hero: arquivo + API + navegador juntos)
├── demos/roteiro-demos.md    (passo a passo de cada demo, com tempos e plano B)
├── requirements.txt
└── SETUP.md
```

## Como rodar

1. Instale as bibliotecas (uma vez só): veja o [SETUP.md](SETUP.md).
2. Abra a pasta no VS Code.
3. Rode um script:
   - `python scripts/cep_api.py`
   - `python scripts/emitir_nf.py`
   - `python scripts/emitir_nf_com_cep.py`

O `login.html` abre sozinho pelo próprio script, você não precisa abrir nada na mão.

Pra **apresentar**, o melhor é o notebook `oficina-python-secco.ipynb`: abra no VS Code e rode célula por célula (Shift+Enter). Cada etapa tem um texto explicando, e o resultado aparece logo abaixo de cada célula, ótimo pra plateia acompanhar.

## Plano B (se a máquina der problema)

Todo o material foi pensado pra rodar **local no VS Code**. Se um computador estiver travado ou sem as bibliotecas, a parte de arquivo e API roda igual no **Google Colab** (basta copiar o `cep_api.py` e a leitura da planilha). A parte do Selenium precisa de máquina local com navegador.

Para publicar no GitHub, veja o README na raiz do repositório `secco-rolerecnplay`.
