"""
emitir_nf.py  -  Automacao de emissao de NF (versao simples)

O que faz: le a planilha de clientes e preenche o formulario sozinho,
uma nota atras da outra, na frente de todo mundo.

Oficina "Python para Automacoes e Integracoes" - SECCO
"""

from pathlib import Path
import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Caminhos (a planilha e a pagina ficam na pasta "dados")
BASE = Path(__file__).resolve().parent.parent
PLANILHA = BASE / "dados" / "NotasEmitir.xlsx"
PAGINA = (BASE / "dados" / "login.html").as_uri()

# 1) Ler a base de clientes (manipulacao de arquivo)
tabela = pd.read_excel(PLANILHA)

# 2) Abrir o navegador. No Selenium moderno o driver e baixado sozinho.
driver = webdriver.Chrome()
driver.get(PAGINA)

# 3) Fazer login
driver.find_element(By.NAME, "usuario").send_keys("sergio.bfj")
driver.find_element(By.NAME, "senha").send_keys("sergio123")
driver.find_element(By.ID, "btnLogin").click()

# Esperar o formulario aparecer (mais seguro que confiar no tempo)
WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.NAME, "nome"))
)

# 4) Preencher e emitir uma nota para cada linha da planilha
for linha in tabela.index:
    driver.find_element(By.NAME, "nome").send_keys(str(tabela.loc[linha, "Cliente"]))
    driver.find_element(By.NAME, "endereco").send_keys(str(tabela.loc[linha, "Endereço"]))
    driver.find_element(By.NAME, "bairro").send_keys(str(tabela.loc[linha, "Bairro"]))
    driver.find_element(By.NAME, "municipio").send_keys(str(tabela.loc[linha, "Municipio"]))
    driver.find_element(By.NAME, "cep").send_keys(str(tabela.loc[linha, "CEP"]))
    driver.find_element(By.NAME, "uf").send_keys(str(tabela.loc[linha, "UF"]))
    driver.find_element(By.NAME, "cnpj").send_keys(str(tabela.loc[linha, "CPF/CNPJ"]))
    driver.find_element(By.NAME, "inscricao").send_keys(str(tabela.loc[linha, "Inscricao Estadual"]))
    driver.find_element(By.NAME, "descricao").send_keys(str(tabela.loc[linha, "Descrição"]))
    driver.find_element(By.NAME, "quantidade").send_keys(str(tabela.loc[linha, "Quantidade"]))
    driver.find_element(By.NAME, "valor_unitario").send_keys(str(tabela.loc[linha, "Valor Unitario"]))
    driver.find_element(By.NAME, "total").send_keys(str(tabela.loc[linha, "Valor Total"]))

    driver.find_element(By.CLASS_NAME, "registerbtn").click()
    time.sleep(1)  # so pra plateia conseguir acompanhar

print("Pronto! Todas as notas foram emitidas.")
time.sleep(3)
driver.quit()
