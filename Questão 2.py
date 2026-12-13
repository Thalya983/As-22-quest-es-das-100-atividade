
convidados = ["Brenna", "Monique", "Saulo", "Pedro", "Ester"]

print("Lista inicial:", convidados)

convidados[3] = "Pedrinho"
print("Lista corrigida:", convidados)

convidados.insert(2, "Maria")
print("Lista com novo convidado:", convidados)

convidados.remove("Saulo")
print("Lista após remover:", convidados)

nome = input("Digite um nome para consultar: ")

if nome in convidados:
    print(nome, "está na lista!")
else:
    print(nome, "não está na lista!")
