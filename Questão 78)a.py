def registrar(item, itens=None):
    if itens is None:
        itens = []

    itens.append(item)
    return itens


print(registrar("A"))
print(registrar("B"))

lista = ["X"]
print(registrar("Y", lista))
print(lista)