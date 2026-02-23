import random

numeros = random.sample(range(100, 1000), 16)

matriz = []
indice = 0
for i in range(4):
    linha = []
    for j in range(4):
        linha.append(numeros[indice])
        indice += 1
    matriz.append(linha)

print("Matriz 4x4:")
for i in range(4):
    print(matriz[i])

maior = matriz[0][0]
linhaMaior = 0

for i in range(4):
    for j in range(4):
        if matriz[i][j] > maior:
            maior = matriz[i][j]
            linhaMaior = i

menorNaLinha = matriz[linhaMaior][0]
for j in range(1, 4):
    if matriz[linhaMaior][j] < menorNaLinha:
        menorNaLinha = matriz[linhaMaior][j]

print(f"\nMaior valor da matriz: {maior}")
print(f"Menor valor da linha {linhaMaior} (onde está o maior): {menorNaLinha}")
input()
