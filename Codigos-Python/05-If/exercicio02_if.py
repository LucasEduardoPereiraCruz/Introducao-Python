# ========== EXERCÍCIO ========== #

email = ["ana@empresa.com", "guilherme@empresa.com", "felipe@empresa.com"]
print(email)


# 1, 2, 3, 4. Padronizar o email para letras minúsculas e sem espaçoes, verificar se o email faz parte dos admins, exibir mensagem de acesso liberado, exibir mensagem de acesso negado 
email_procurado = input ("Digite o email correto: ")
email_procurado = email_procurado.upper()

if email_procurado in email: 
    print("Acesso liberado! Bem vindo ao painel de controle")
else: 
    print("Acesso negado! Você não tem permissões de adm")