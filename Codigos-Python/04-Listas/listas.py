lista_nomes = ["Lucas", "Eduardo", "João", "Márcia", "Valdir"]

# Tamanho da lista 
print(len(lista_nomes))


# Pegar um item da lista - Sempre pela posição do elemento 
## Quando vc coloca números negativos (a partir do -1) ele conta a lista de trás para frente
## No caso aqui o -1 seria o Valdir
primeiro = lista_nomes[0]
print(primeiro)


# Encontrar um item da lista 
existe_lista = "Lucas" in lista_nomes
print(existe_lista)
## Você também pode achar um elemento por texto, ai ele vai te dar a posição desse elemento
## o Lucas está na posição 0
posicao_lucas = lista_nomes.index("Lucas")
print(posicao_lucas)


# Outro exemplo 
lista_vendas = [100, 200, 300, 400, 500]

# Total 
total_vendas = sum(lista_vendas)
print("O total de vendas foi de: ", total_vendas)

# Maior valor 
maior_valor = max(lista_vendas)
print("O maior valor foi de: ", maior_valor)

# Menor valor
menor_valor = min(lista_vendas)
print("O menor valor foi de: ", menor_valor)

# Media de vendas
media_vendas = total_vendas / len(lista_vendas)
print(media_vendas)


# Outro exemplo 
## Esse código já atualiza na lista diretamente 
lista_precos = [5000, 3000, 2000]
novo_valor = lista_precos[0] * 1.1
lista_precos[0] = novo_valor
print(lista_precos)


# Adicionar um elemento na lista
lista_precos.append(600)
print(lista_precos)

# Remover um elemento 
lista_nomes.remove("Lucas")
print(lista_nomes)

lista_precos.remove(600)
print(lista_precos)


# Juntar duas listas
## Usamos o extend para adicionar elementos em outras listas
## Se usarmos o append ele pega a lista nova e joga dentro da lista que você quer, assim tendo uma lista dentro de outra
## O que não é o recomendado. O extend ele joga apenas os elementos, assim ficando correto 
novas_contratacoes = ["Diego", "Mirele"]
lista_nomes.extend(novas_contratacoes)
print(lista_nomes)


# Ordenar uma lista 
## sort() é para fazer a ordem crescente 
## sort(reverse=True) é para ordem decrescente 
lista_precos.sort(reverse=True)
print(lista_precos)