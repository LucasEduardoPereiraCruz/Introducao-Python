faturamento = input("Digite o faturamento desse mês: ") # Sempre vem uma string
#R$800 para ser transformado em float temos que tirar o R$ da jogada, pq ele não pode virar um float 
faturamento = faturamento.replace("R$", "") # 800
faturamento = float(faturamento) # 800 

print(faturamento)

custo = 300

lucro = faturamento - custo

print(f"O faturamento foi de {faturamento} e o lucro foi de {lucro}")