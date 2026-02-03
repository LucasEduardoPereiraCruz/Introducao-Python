# ========== EXERCÍCIO ========== #

# 1. Pedir para o usuário digitar o valor bruto (Ex: R$ 5.000,00)
fat = input("Digite o valor do faturamento: ")

# 2. Limpar o texto removendo o "R$" e trocando a vírgula por ponto.
fat = fat.replace("R$", "").replace(".", "").replace(",", ".")

# 3. Converter para número decimal (float).
fat_numerico = float(fat) # 5000 

# 4. Calcular o valor do imposto (15% do valor bruto).
imposto = 0.15
imposto = fat_numerico * imposto

# 5. Exibir uma mensagem formatada com f-string mostrando o valor do imposto com duas casas decimais.
print(f"Imposto pago: R${imposto:,.2f}")
