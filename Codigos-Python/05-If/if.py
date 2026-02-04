# if condição ou comparação
#   Tudo que vc quer que aconteça se essa condição for verdadeira
# else: 
#   caso o contrário, ele vai executar oq está aqui

vendas = 1500
meta = 600

# Executa quando bate a meta (maior q 600)
if vendas >= meta: 
    print("Batemos a meta de vendas")
    # Executa quando bate o dobro da meta (meta 600 - dobro 1200 ou maior q 1200) ou qquando passa perto 
    if vendas >= (2 * meta): 
        print("Muito fácil, batemos mais que o dobro da meta")
    else: 
        print("passamos por pouco")
# Executa quando não batemos a meta (menor q 600)        
else: 
    vendas_faltantes = meta - vendas
    print(f"Faltaram {vendas_faltantes} vendas")


# Faixa de bônus    
# 50 se ele bateu a meta 
# 100 se ele bateu mais que o dobro da meta 
# 0 se ele não bateu a meta 

meta_funcionario = 500
vendas_funcionarios = 450 

if vendas_funcionarios >= (2 * meta_funcionario): 
    bonus= 100
# elif é caso a primeira condição seja falsa, eu quero verificar uma nova condição
# ele só chega no else se todos forem falsos
elif vendas_funcionarios >= meta_funcionario: 
    bonus = 50
else:
    bonus = 0

print(bonus)


# Cadastro de produto 
lista_produtos = ["iphone", "mac", "apple Watch", "airpod"]

produto_a_cadastrar = input("Digite o nome de um produto: ")
produto_a_cadastrar = produto_a_cadastrar.lower()


if produto_a_cadastrar in lista_produtos:
    print("Produto já cadastrado")
else: 
    lista_produtos.append(produto_a_cadastrar)

print(lista_produtos)


# Mais de uma condição 
meta_empresa = 500
meta_funcionario = 50 
vendas_empresa = 590
vendas_funcionarios = 45

# (and) Só vai ganhar bônus se a empresa e o funcionario bateram a meta, se uma dessas condições for falsa, fica sem bônus
# (or) ganha bônus caso uma delas forem verdadeira
if vendas_funcionarios >= meta_funcionario or vendas_empresa >= meta_empresa:
    print("Vai ganhar bonus")
else: 
    print("Sem bonus")