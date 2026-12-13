saldo = 0.0

while True:
    print("\n1 - Depositar")
    print("2 - Sacar")
    print("3 - Consultar saldo")
    print("0 - Sair")

    opcao = int(input("Escolha: "))

    if opcao == 0:
        print("Programa encerrado")
        break

    elif opcao == 1:
        valor = float(input("Valor do depósito: R$ "))

        if valor > 0:
            saldo += valor
            print("Depósito realizado")
        else:
            print("Depósito rejeitado")

    elif opcao == 2:
        valor = float(input("Valor do saque: R$ "))

        if valor <= 0:
            print("Saque rejeitado: valor inválido")
        elif valor > saldo:
            print("Saque rejeitado: saldo insuficiente")
        else:
            saldo -= valor
            print("Saque realizado")

    elif opcao == 3:
        print(f"Saldo: R$ {saldo:.2f}")

    else:
        print("Opção desconhecida")