texto = input("Digite um texto: ").lower()

a = texto.count("a")
e = texto.count("e")
i = texto.count("i")
o = texto.count("o")
u = texto.count("u")

print("a:", a)
print("e:", e)
print("i:", i)
print("o:", o)
print("u:", u)
print("Total:", a + e + i + o + u)