faturamento = 1000
custo = 300
lucro = faturamento - custo


mensagem = "O lucro foi de " + str(lucro) + " e o faturamento foi de " + str(faturamento)
print(mensagem) 


# f = string (Texto formatado) ele python entende que vc quer substituir a palavra pela variável 
# forma mais recomendada 
# formatação numérica (lucro:.2f) float, pode ser em %.
texto = f"O lucro foi de R${lucro:.2f} e o faturamento foi de R${faturamento:.2f}"
print(texto)


# fórmulas/funções de texto 
email = "EMAIL_FALSO_DO_LUCAS@gmail.com"

email = email.lower() # Coloca em letra minúscula 
email = email.upper() # Coloca em letra maiúscula  

print(email)


# Tamanho de um texto 
# len vem de length 
tamanho_texto = len(email)
print(tamanho_texto)

# Posição de um caracter no texto 
posicao = email.find("@")
print(posicao) # Resultado = 11 pq começa a contar do 0

# Pedaços de um texto 
# Até a posição 10 ele pega e exclui, por isso aparece apenas meu nome e não até o @
nome_usuario = email[:posicao]
print(nome_usuario)


# Trocar um pedaço de texto 
# replace() ele quer saber qual texto vai sair e qual vai entrar 
# Python é case sensitive, ele não ignora letras maiusculas e minusculas, então eu tenho q passar o meu email para o lower(minusculo), pq eu mandei trocar meu gmail para yahoo em minusculo
email = email.lower() # Coloca em letra minúscula
email = email.replace("gmail.com", "yahoo.com") 
print(email)



# title, capitalize, upper
nome = "lucas eduardo"
print(nome.capitalize()) # Primeira letra maiúscula 
print(nome.title()) # Primeira letra de cada palavra maiúscula 
print(nome.upper()) # Tudo maiúsculo 
print(nome)