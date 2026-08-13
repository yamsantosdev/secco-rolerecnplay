# Roteiro dos demos (passo a passo)

Cada demo com o objetivo, o que digitar, o que a plateia vê e o plano B. Lembrete: comandos digitados direto no CMD usam **um** `%`; dentro de `.bat`, **dois** `%%`.

---

## Demo 0, Teaser de abertura

**Quando:** no fim do bloco de slides, entrando na prática.
**Objetivo:** o primeiro "uhh" da plateia.

Digite:

```bat
color 0a
title Oficina CMD - SECCO
for /l %i in (1,1,10) do mkdir pasta%i
```

**A plateia vê:** a tela virar verde estilo Matrix e 10 pastas nascerem de uma vez.

**Limpar depois:**

```bat
for /l %i in (1,1,10) do rmdir pasta%i
```

**Plano B:** se o `for` der erro, crie uma pasta só com `mkdir teste`, o efeito Matrix do `color 0a` já garante a reação.

---

## Demo 1, Desmistificar (todo mundo junto)

**Objetivo:** tirar o medo. Todo mundo digita junto.

```bat
cd Desktop
mkdir demo & cd demo
echo Ola Recnplay > teste.txt
type teste.txt
copy teste.txt copia.txt
ren copia.txt renomeado.txt
dir
ipconfig
ping google.com
```

**A plateia vê:** criam um arquivo, leem, copiam, renomeiam e listam, e cada um descobre o próprio IP com o `ipconfig`. Momento pessoal.

**Plano B:** se alguém travar na navegação, todos rodam `cd %userprofile%\Desktop` pra ficarem no mesmo lugar.

---

## Demo 2, Desafio GUI vs CMD (o que faz rir)

**Objetivo:** mostrar o poder do terminal de forma visual e engraçada.

**Preparação (antes da oficina):** rode o `criar-bagunca.bat` pra gerar a pasta `bagunca` com ~30 arquivos.

**No palco:** um voluntário organiza no mouse enquanto o Lemos faz num comando só. Entre na pasta e rode uma das opções:

Renomear todos os `.jpeg` para `.jpg`:

```bat
ren *.jpeg *.jpg
```

Ou jogar todas as imagens numa pasta:

```bat
mkdir Imagens & move *.jpg Imagens
```

Ou o organizador completo:

```bat
organiza.bat
```

**A plateia vê:** o voluntário ainda arrastando arquivos enquanto o terminal já terminou. Cai a ficha.

**Plano B:** tenha o `organiza.bat` pronto na pasta, se um comando ao vivo falhar, um duplo-clique resolve.

---

## Demo 3, Turbinar (o antes e depois)

**Objetivo:** mostrar que o CMD feio pode ser poderoso e bonito.

Mostre, em sequência:

1. **Clink**, comece a digitar `ipconf` e aperte Tab (autocompleta); aperte `Ctrl+R` e busque um comando no histórico.
2. **doskey**, crie um atalho ao vivo:
   ```bat
   doskey ll=dir
   ll
   ```
3. **Windows Terminal**, abra uma segunda aba com `Ctrl+Shift+T`.
4. **O `.bat`**, mostre o `organiza.bat` ou o `novo-projeto.bat` transformando trabalho manual em um clique.

```bat
novo-projeto.bat
```

**A plateia vê:** o mesmo CMD de sempre, agora com autocompletar, histórico, atalhos e automação.

**Plano B:** se o Clink não estiver ativo, foque no `.bat`, é o que mais impressiona mesmo.

---

## Demo 4, Conversar com IA (o ápice)

**Objetivo:** o "uau" final. A plateia manda, a IA obedece.

Peça uma tarefa em português pra plateia e digite:

```bat
copilot -p "achar todos os arquivos maiores que 100MB nesta pasta"
copilot -p "renomear todos os arquivos .txt para .md"
copilot -p "matar o processo que esta usando a porta 3000"
```

**A plateia vê:** eles falam em português, a IA devolve o comando pronto e vocês rodam na hora.

**Fechamento da ideia:** cite o terminal agêntico, o Copilot CLI, o Claude e afins fazendo tarefas de várias etapas sozinhos. É pra onde o terminal está indo.

**Plano B (importante):** essa demo depende de internet e de assinatura do Copilot. Tenha uma **gravação de tela** rodando os mesmos comandos, pronta pra mostrar caso o Wi-Fi caia.

---

## Ordem final e tempos

Teaser (abertura) → Demo 1 (0:10) → Demo 2 (0:30) → Demo 3 (0:35) → respiro (0:55) → Demo 4 (1:00) → fechamento com QR (1:20).
