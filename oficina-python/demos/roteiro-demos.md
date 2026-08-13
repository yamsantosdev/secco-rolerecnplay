# Roteiro dos demos (passo a passo), Oficina de Python

Duração: 15h40 às 17h10 (90 min). **Planeje ~70 min de conteúdo e guarde ~20 de colchão**, em oficina prática o tempo sempre escapa.

Marcação: [ESSENCIAL] tem que mostrar; [CORTÁVEL] só se sobrar tempo. Se apertar, você já sabe o que sacrificar sem entrar em pânico.

---

## Antes de começar (véspera)

- Rodar `pip install pandas requests selenium openpyxl` em todas as máquinas (ou pré-instalado pela organização).
- Confirmar que o Chrome/Edge abre e que há internet (a API precisa).
- Testar os três scripts na máquina do palco.
- Ter uma **gravação de tela** de reserva rodando `emitir_nf_com_cep.py`, caso o Wi-Fi caia.

---

## Demo 1, Python fala com o mundo  [ESSENCIAL]  (~12 min)

**Objetivo:** tirar o medo. Em 4 linhas o Python já conversa com outro sistema.

Rode `scripts/cep_api.py`, digite um CEP e mostre endereço, bairro, cidade e UF chegando.

**A plateia vê:** você digita um número, e o Python devolve um endereço completo. "Só isso e já funciona?"

**Hands-on:** todo mundo digita as 4 linhas (ou abre o script) e roda com o próprio CEP. Momento pessoal.

---

## Demo 2, A planilha vira ação  [ESSENCIAL]  (~18 min)

**Objetivo:** conectar arquivo + navegador. O Python lê a planilha e preenche o sistema sozinho.

Rode `scripts/emitir_nf.py`. O navegador abre, faz login e começa a preencher e emitir as notas uma a uma.

**A plateia vê:** o Chrome se mexendo sozinho, digitando e clicando. É o "uau" visual da oficina.

**Plano B:** se o Selenium travar, mostre a gravação de reserva, o efeito é o mesmo.

---

## Demo 3, O projeto completo  [ESSENCIAL]  (~22 min)

**Objetivo:** o hero. Juntar os três níveis: arquivo + API + navegador.

Rode `scripts/emitir_nf_com_cep.py`. Agora a planilha só tem o CEP, o endereço é buscado na API na hora e o Selenium preenche a nota com esses dados.

**A plateia vê:** dados incompletos (só CEP) virando notas completas automaticamente. Isso é "conectar sistemas com poucas linhas".

**Fale enquanto roda:** "quando o sistema tem API, a gente usa a API; quando não tem, a gente automatiza o navegador. O Python faz a ponte."

---

## Demo 4, Python + IA  [CORTÁVEL]  (~10 min, conduzida por vocês)

**Objetivo:** dar a cara de 2026. Um script manda um texto (ex.: a descrição do produto) pra uma API de IA e ela classifica ou resume.

Como precisa de uma chave de API, **não é hands-on**, é demonstração de vocês. Se o tempo apertar, corte sem dó; ela é o brinde, não o prato principal.

---

## Fechamento  [ESSENCIAL]  (~8 min)

Recap da escada (arquivo → API → navegador). QR code do repositório da SECCO pra galera levar tudo pra casa. Frase de efeito: "automação não é sobre saber muito código, é sobre resolver o problema certo com poucas linhas".

---

## Resumo de tempo

Demo 1 (12) + Demo 2 (18) + Demo 3 (22) + Fechamento (8) = **60 min essenciais**.
Sobra ~30 min de colchão pra dúvidas, imprevistos e a Demo 4 opcional. Se tudo correr liso, você usa o extra pra ajudar quem ficou pra trás e pra Q&A.
