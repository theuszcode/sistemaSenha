# Senha
senha_permitida = 123
senha_digitada = int(input("Digite a Senha: "))

if senha_digitada == senha_permitida:
    print("Digite a segunda senha")
else:
    print("Acesso Negado")
    quit()

# Senha 2
senha_permitida2 = 456
senha_digitada2 = int(input("Senha: "))

if senha_digitada2 == senha_permitida2:
    print("Digite a Terceira senha")
else:
    print("Acesso Negado")
    quit()

# Senha 3
senha_permitida3 = 789
senha_digitada3 = int(input("Senha: "))

if senha_digitada3 == senha_permitida3:
    print("Acesso Autorizado")
else:
    print("Acesso Negado")
    quit()