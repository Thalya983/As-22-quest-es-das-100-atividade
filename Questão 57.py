notas = []

while len(notas) < 5:
    nota = float(input("Digite uma nota de 0 a 10: "))

    if 0 <= nota <= 10:
        notas.append(nota)
    else:
        print("Nota inválida. Digite novamente.")

media = sum(notas) / len(notas)
acima_media = sum(1 for nota in notas if nota >= media)

print("Notas:", notas)
print(f"Média: {media:.2f}")
print("Notas maiores ou iguais à média:", acima_media)