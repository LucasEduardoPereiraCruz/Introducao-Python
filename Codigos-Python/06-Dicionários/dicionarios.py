lista_produtos = ["iphone", "mac", "apple watch", "airpod"]
lista_precos = [10000, 15000, 5000, 2000]


# Dicionário = {chave: valor, chave: valor, chave: valor, chave: valor}
dic_produtos = {"iphone": 10000, "mac": 15000, "apple watch": 5000, "airpod": 2000}


# pegar as chaves do dicionário 
print(dic_produtos.keys())

#pegar os valores do dicionário 
print(dic_produtos.values())

# pegar um item - dicionario["chave"]
preco_iphone = dic_produtos["iphone"]
print(preco_iphone)

# editar um item 
dic_produtos["mac"] = dic_produtos["mac"] * 1.1
print(dic_produtos)

# adicionar um item 
dic_produtos["apple tv"] = 14000
print(dic_produtos)

# remover um item 
dic_produtos.pop("mac")
print(dic_produtos)

# verificar se um item existe no dicionario 
if "iphone" in dic_produtos: 
    print("Produto encontrado")
else: 
    print("Não encontrado")    



# Como tornar 2 listas em 1 dicionário
lista_produtos = ["iphone", "mac", "apple watch", "airpod"]
lista_precos = [10000, 15000, 5000, 2000]

# O Zip torna algo em dicionário, e ele junta o primeiro de uma lista com o primeiro da outra lista

novo_dicionario = dict(zip(lista_produtos, lista_precos))
print(novo_dicionario)