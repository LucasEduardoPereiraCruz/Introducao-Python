# ========== EXERCÍCIO ========== #

lista_vendas = [2000, 5000, 1000, 8000, 3000]

total_comissao = 0

# 1. Vendas acima de 4.000, comissão de 10% 
for venda in lista_vendas:
    if venda > 4000: 
        comissao = venda * 0.10
# 2. Vendas até 4.000, comissão de 5%
    else:
        comissao = venda * 0.05

    total_comissao = total_comissao + comissao


print(f"Total de comissão foi de R${total_comissao:.2f}")