
# Forma mais básica de usar uma função
def se_inscrever_canal(): 
    print("Se inscreva no canal")
    print("Deixa o like")

se_inscrever_canal()

print("-" * 40)


dic_produtos = {"iphone": 10000, "mac": 15000, "apple watch": 5000, "airpod": 2000}

#Definir tudo o que eu preciso fazer para obter um novo preço
# A função tem que receber o preço atual do produto e me dar como resposta o novo preço
def calcular_novo_preco(preco): 
    inflacao = 0.05
    iss = 0.07
    novo_preco = preco * (1 + (inflacao + iss))
    return novo_preco


for item in dic_produtos: 
    preco_original = dic_produtos[item]
    novo_preco = calcular_novo_preco(preco_original)
    dic_produtos[item] = novo_preco

print(dic_produtos)    