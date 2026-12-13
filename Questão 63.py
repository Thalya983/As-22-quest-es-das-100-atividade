sala = [[False for _ in range(6)] for _ in range(5)]

while True:
    print("\n1 - Mostrar sala")
    print("2 - Reservar lugar")
    print("3 - Cancelar reserva")
    print("4 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        ocupados = 0

        print("Sala (L = livre, O = ocupado):")
        for linha in sala:
            print(" ".join("O" if lugar else "L" for lugar in linha))
            ocupados += sum(linha)

        print("Lugares ocupados:", ocupados)

    elif opcao in ("2", "3"):
        linha = int(input("Linha (1 a 5): "))
        coluna = int(input("Coluna (1 a 6): "))

        if not (1 <= linha <= 5 and 1 <= coluna <= 6):
            print("Coordenadas inválidas.")
            continue

        linha -= 1
        coluna -= 1

        if opcao == "2":
            if sala[linha][coluna]:
                print("Lugar já ocupado.")
            else:
                sala[linha][coluna] = True
                print("Reserva realizada com sucesso.")
        else:
            if not sala[linha][coluna]:
                print("O lugar está livre.")
            else:
                sala[linha][coluna] = False
                print("Reserva cancelada.")

    elif opcao == "4":
        print("Sistema encerrado.")
        break

    else:
        print("Opção inválida.")