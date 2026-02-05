# Tupla é como se fosse uma lista imutável, vc não add elemento, remove, etc...


# Não existe uma terceira coordenada (longitude e latitude), por isso é uma lista imutável 
coordenadas =  (10.233123, 1.34234)
print(coordenadas)

# unpacking - desempacotar = é vc pegar uma tupla e atribuir os valores dela a uma variável
latitude , longitude = coordenadas
print(latitude)
print(longitude)


# Bônus 1: por venda -> incentiva a qtde de vendas
# Bônus 2: 1% do valor de vendas -> incentiva a vender produtos mais caros

vendas_funcionarios = [10, 20, 50, 50, 600, 50, 60, 400]


# Tuplas para funções
def calcular_bonus(lista_vendas):
    bonus1 = 2 * len(lista_vendas) 
    bonus2 = 0.01 * sum(lista_vendas)
    return bonus1, bonus2

resultado_bonus = calcular_bonus(vendas_funcionarios)
print(resultado_bonus)

# Unpacking 
bonus1, bonus2 = resultado_bonus
print(bonus1)
print(bonus2)


# Tuplas com for
lista_venda = [("Lira", 100), ("Alon", 50), ("Manu", 300)]

for item in lista_venda: 
    vendedor, vendas = item
    print(f"O {vendedor} vendeu {vendas}")

# Pode ser feito também assim: 
# for vendedor, vendas in lista_venda
   #print(f"O {vendedor} vendeu {vendas}") 
## O python entende que a lista que vc está percorrendo é uma tupla por ter 2 valores (Nome do vendedor e R$ da venda)
## ent ele entende que o vendedor é associada a primeira variável e o número para a segunda variável    