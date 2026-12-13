senha_correta = "python123"
tentativas = 0
acertou = False

while tentativas < 3 and not acertou:
    senha = input("Digite a senha: ")
    tentativas += 1

    if senha == senha_correta:
        acertou = True

if acertou:
    print("Acesso permitido")
else:
    print("Acesso bloqueado")

print("Tentativas usadas:", tentativas)