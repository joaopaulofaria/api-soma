import requests

URL = "http://127.0.0.1:5000/api/soma"

# Agora os dados vão no corpo da requisição (JSON)
corpo = {
    "a": 10,
    "b": 7
}

# Parâmetros que viajam no cabeçalho (header)
cabecalhos = {
    "X-Cliente": "turma-ciberseguranca"
}

resposta = requests.post(
    URL,
    json=corpo,
    headers=cabecalhos
)

print("Status:", resposta.status_code)
print("Corpo (JSON):", resposta.json())

# Esperado:
# {
#     "resultado": 17,
#     "chamado_por": "turma-ciberseguranca"
# }