notas = []
soma = 0

for i in range(4):
    n = float(input("Digite a nota: "))
    notas.append(n)
    soma += n

media = soma / 4

print("Notas:", notas)
print("Média:", media)
