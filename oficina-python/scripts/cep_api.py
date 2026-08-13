"""
cep_api.py  -  Integracao com API: um CEP vira um endereco completo.

Usa a ViaCEP, uma API brasileira gratuita e SEM chave.
Mostra que "conectar com outro sistema" cabe em 4 linhas.

Oficina "Python para Automacoes e Integracoes" - SECCO
"""

import requests

cep = input("Digite um CEP (so numeros): ").strip() or "50030230"

resposta = requests.get(f"https://viacep.com.br/ws/{cep}/json/")
dados = resposta.json()

print()
print("Logradouro:", dados.get("logradouro"))
print("Bairro:    ", dados.get("bairro"))
print("Cidade:    ", dados.get("localidade"))
print("UF:        ", dados.get("uf"))
