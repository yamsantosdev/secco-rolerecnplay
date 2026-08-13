# SETUP, Oficina de Python

As máquinas do local já têm **Python** e **VS Code**. Falta só instalar as bibliotecas que os scripts usam. É uma linha:

```bat
pip install pandas requests selenium openpyxl
```

O que cada uma faz:

- **pandas**, lê a planilha Excel.
- **requests**, conversa com a API (ViaCEP).
- **selenium**, controla o navegador.
- **openpyxl**, é o que o pandas usa por baixo pra abrir arquivos `.xlsx` (sem ele, o `read_excel` quebra).

## Sobre o Selenium (importante)

No Selenium moderno **você não precisa mais** do `webdriver_manager` nem baixar o ChromeDriver na mão, ele resolve o driver sozinho. Basta ter o **Google Chrome** (ou Edge) instalado, o que quase toda máquina já tem.

## Dica de ouro pro dia

Se você conseguir acesso às máquinas antes do evento, rode aquele `pip install` em todas (ou peça pra organização deixar pré-instalado). Assim a oficina começa com **zero minuto perdido em instalação**, que é onde o tempo mais escapa.

## Teste rápido (30 segundos)

Rode isto pra confirmar que está tudo certo:

```bat
python -c "import pandas, requests, selenium, openpyxl; print('tudo certo!')"
```

Se aparecer `tudo certo!`, pode ir com fé.
