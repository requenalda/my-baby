import json
#uma string no formato de JSON
dados_json = '{"nome":"Ana", "idade":25, "cidade":"são paulo"}'

dados_python = json.loads(dados_json)

print(dados_python["nome"])
print(dados_python["idade"])
print(dados_python["cidade"])