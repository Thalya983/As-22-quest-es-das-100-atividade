soma = 0
quantidade = 0

numero = int(input("Digite um inteiro (0 encerra): "))

while numero != 0:
    soma += numero
    quantidade += 1
    numero = int(input("Digite outro inteiro (0 encerra): "))

print("Soma:", soma)
print("Quantidade:", quantidade)