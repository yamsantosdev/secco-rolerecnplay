"""
emitir_nf_com_cep.py  -  O PROJETO COMPLETO (o hero da oficina)

Junta os tres niveis de automacao em um so fluxo:
  1) ARQUIVO   -> le a planilha de clientes (pandas)
  2) API       -> pega so o CEP e busca endereco, bairro, cidade e UF (ViaCEP)
  3) NAVEGADOR -> preenche e emite a nota sozinho (Selenium)

"Conectar sistemas com poucas linhas de codigo" na pratica.

Oficina "Python para Automacoes e Integracoes" - SECCO
"""

from pathlib import Path
import time
import requests
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE = Path(__file__).resolve().parent.parent
PLANILHA = BASE / "dados" / "clientes_cep.xlsx"
PAGINA = (BASE / "dados" / "login.html").as_uri()


def buscar_endereco(cep):
    """Recebe um CEP e devolve os dados de endereco pela API ViaCEP."""
    cep = str(cep).replace("-", "").replace(".", "").strip()
    return requests.get(f"https://viacep.com.br/ws/{cep}/json/").json()


# 1) ARQUIVO: ler a planilha (aqui so tem CEP, sem endereco)
tabela = pd.read_excel(PLANILHA)

# 3) Abrir o navegador e logar
driver = webdriver.Chrome()
driver.get(PAGINA)
driver.find_element(By.NAME, "usuario").send_keys("sergio.bfj")
driver.find_element(By.NAME, "senha").send_keys("sergio123")
driver.find_element(By.ID, "btnLogin").click()
WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.NAME, "nome"))
)

for linha in tabela.index:
    # 2) API: o endereco vem do CEP, nao da planilha
    endereco = buscar_endereco(tabela.loc[linha, "CEP"])

    driver.find_element(By.NAME, "nome").send_keys(str(tabela.loc[linha, "Cliente"]))
    driver.find_element(By.NAME, "endereco").send_keys(endereco.get("logradouro", ""))
    driver.find_element(By.NAME, "bairro").send_keys(endereco.get("bairro", ""))
    driver.find_element(By.NAME, "municipio").send_keys(endereco.get("localidade", ""))
    driver.find_element(By.NAME, "cep").send_keys(str(tabela.loc[linha, "CEP"]))
    driver.find_element(By.NAME, "uf").send_keys(endereco.get("uf", ""))
    driver.find_element(By.NAME, "cnpj").send_keys(str(tabela.loc[linha, "CPF/CNPJ"]))
    driver.find_element(By.NAME, "inscricao").send_keys(str(tabela.loc[linha, "Inscricao Estadual"]))
    driver.find_element(By.NAME, "descricao").send_keys(str(tabela.loc[linha, "Descrição"]))
    driver.find_element(By.NAME, "quantidade").send_keys(str(tabela.loc[linha, "Quantidade"]))
    driver.find_element(By.NAME, "valor_unitario").send_keys(str(tabela.loc[linha, "Valor Unitario"]))
    driver.find_element(By.NAME, "total").send_keys(str(tabela.loc[linha, "Valor Total"]))

    driver.find_element(By.CLASS_NAME, "registerbtn").click()
    print(f"Nota de {tabela.loc[linha, 'Cliente']} emitida! "
          f"Endereco veio da API: {endereco.get('logradouro')}")
    time.sleep(1)

print()
print("Concluido! Arquivo + API + navegador trabalhando juntos.")
time.sleep(3)
driver.quit()
