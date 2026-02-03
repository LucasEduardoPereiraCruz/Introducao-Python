# Anotações para facilitar a leitura do código, o que cada número é 
faturamento = 1000 # Int
custo = 300 
imposto = 0.2 # Float
lucro1 = faturamento - custo - imposto * faturamento


faturamento = 600 
lucro2 = faturamento - custo - imposto * faturamento
print(lucro1)
# print(lucro)
# Não se deve por print(lucro) duas vezes por último pq ele não calcula o primeiro valor
# A não ser que vc coloque lucro1 e lucro2, ai funciona
print(lucro2)


# Tipos de variaveis
# int -> números inteiros 
# Float -> números com casa decimal
# Strings -> textos (str)
# Booleanos -> Verdadeiro ou falso (True/False)

print("O lucro da loja no primeiro mes foi de", lucro1)
print("O lucro da loja no segundo mes foi de", lucro2)

print("O lucro da loja foi de", lucro1, "para o primeiro mes")
print("O lucro da loja foi de", lucro2, "para o segundo mes")

margem_lucro = lucro2 / faturamento # Só pode ser do lucro2 pq o faturamento foi alterado no meio do caminho
print("Margem de lucro de", margem_lucro)

meta = 0.2 # True  0.4 False 

bateu_meta = margem_lucro >= meta # Booleana
print(bateu_meta)


# =============================================
# mod % (resto da divisão)
# // (parte inteira da divisão) 

duracao_contrato = 140 # meses

anos = duracao_contrato // 12
meses_sobra = duracao_contrato % 12

print("O contrato tem", anos, "anos e", meses_sobra, "meses")
