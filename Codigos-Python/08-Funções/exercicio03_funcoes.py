# ========== EXERCÍCIO ========== #

def analisar_margem(faturamento, custo): 
    lucro = faturamento - custo 
    margem = lucro / faturamento 
    if margem >= 0.3: 
        return f"Margem saúdavel. Lucro: R${lucro:,.2f}"
    else: 
        return f"Margem baixa. Lucro: R${lucro:,.2f}"

print(analisar_margem(10000, 6000))