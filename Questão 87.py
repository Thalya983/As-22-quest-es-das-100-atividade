def busca_sequencial(lista, alvo):
    consultas = 0

    for indice, valor in enumerate(lista):
        consultas += 1

        if valor == alvo:
            return indice, consultas

    return -1, consultas


def busca_binaria(lista, alvo):
    # Pré-condição: lista em ordem crescente.
    inicio = 0
    fim = len(lista) - 1
    consultas = 0

    while inicio <= fim:
        meio = (inicio + fim) // 2
        consultas += 1

        if lista[meio] == alvo:
            return meio, consultas
        elif lista[meio] < alvo:
            inicio = meio + 1
        else:
            fim = meio - 1

    return -1, consultas


lista = [2, 4, 6, 8, 10, 12, 14]
lista_ordenada = sorted(lista)

for dados in [lista, []]:
    for alvo in [8, 5]:
        indice, consultas = busca_sequencial(dados, alvo)
        print("Sequencial:", dados, alvo, indice, consultas)

for dados in [lista_ordenada, []]:
    for alvo in [8, 5]:
        indice, consultas = busca_binaria(dados, alvo)
        print("Binária:", dados, alvo, indice, consultas)