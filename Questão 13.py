n1 = float(input("Primeira nota: "))
n2 = float(input("Segunda nota: "))
n3 = float(input("Terceira nota: "))

# Média = (n1*2 + n2*3 + n3*5) / (2+3+5)
media = (n1 * 2 + n2 * 3 + n3 * 5) / 10

print(f"Média ponderada: {media:.2f}")