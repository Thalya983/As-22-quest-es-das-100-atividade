agenda = {}

while True:
    print("\n1 - Cadastrar")
    print("2 - Consultar")
    print("3 - Excluir")
    print("4 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        identificador = input("Identificador: ").strip()

        if not identificador:
            print("Identificador vazio não permitido.")
        elif identificador in agenda:
            print("Identificador já cadastrado.")
        else:
            nome = input("Nome: ").strip()
            telefone = input("Telefone: ").strip()

            agenda[identificador] = {
                "nome": nome,
                "telefone": telefone
            }
            print("Contato cadastrado.")

    elif opcao == "2":
        identificador = input("Identificador: ").strip()

        if identificador in agenda:
            print("Nome:", agenda[identificador]["nome"])
            print("Telefone:", agenda[identificador]["telefone"])
        else:
            print("Contato não encontrado.")

    elif opcao == "3":
        identificador = input("Identificador: ").strip()

        if identificador in agenda:
            del agenda[identificador]
            print("Contato excluído.")
        else:
            print("Contato não encontrado.")

    elif opcao == "4":
        break

    else:
        print("Opção inválida.")