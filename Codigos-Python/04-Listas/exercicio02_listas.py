# ========== EXERCÍCIO ========== #

estoque = ["monitor", "teclado", "mouse", "headset"]
print(estoque)

# 1. Adicionar webcam ao final da lista
estoque.append("Webcam")
print(estoque)

# 2. Alterar o nome do teclado para teclado mecânico
estoque[1] = "teclado mecanico"
print(estoque)

# 3. Verificar se a impressora está no estoque 
existe_estoque = "Impressora" in estoque
print(existe_estoque)

# 4. Remover o mouse da lista, pois saiu de linha 
estoque.remove("mouse")
print(estoque)