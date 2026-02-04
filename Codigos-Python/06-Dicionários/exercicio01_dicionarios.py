# ========== EXERCÍCIO ========== #

lista_clientes = ["Lira", "Alon", "Julia"]
lista_precos = [5000, 3000, 4500]

dic_clientes = {"Lira": 5000, "Alon": 3000, "Julia": 4500}
print(dic_clientes)

# 1. Atualize o valor do cliente Alon somando o novo valor com o faturamento antigo 
dic_clientes["Alon"] = dic_clientes["Alon"] * 1.5
print(dic_clientes)

# Adicione um novo cliente chamado "Marcos" com um faturamento de R$2.000
dic_clientes["Marcos"] = 2000

# Exiba o dicionário atualizado 
print(dic_clientes)
