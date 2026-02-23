import random

matriz = []
for i in range(5):
    linha = []
    for j in range(5):
        linha.append(random.randint(10, 99))
    matriz.append(linha)

print("Matriz original:")
for linha in matriz:
    print(linha)

somaA = 0
print("\nPadrão a) Cruz (linha e coluna central):")
for i in range(5):
    linha = []
    for j in range(5):
        if i == 2 or j == 2:
            somaA += matriz[i][j]
            linha.append(matriz[i][j])
        else:
            linha.append(0)
    print(linha)
print("Soma dos valores (a):", somaA)

somaB = 0
print("\nPadrão b) Moldura:")
for i in range(5):
    linha = []
    for j in range(5):
        if i == 0 or i == 4 or j == 0 or j == 4:
            somaB += matriz[i][j]
            linha.append(matriz[i][j])
        else:
            linha.append(0)
    print(linha)
print("Soma dos valores (b):", somaB)

somaC= 0
print("\nPadrão c) Triângulo superior esquerdo:")
for i in range(5):
    linha = []
    for j in range(5):
        if j <= i:
            somaC += matriz[i][j]
            linha.append(matriz[i][j])
        else:
            linha.append(0)
    print(linha)
print("Soma dos valores (c):", somaC)

somaD = 0
print("\nPadrão d) Xadrez (posição par de linha+coluna):")
for i in range(5):
    linha = []
    for j in range(5):
        if (i + j) % 2 == 0:
            somaD += matriz[i][j]
            linha.append(matriz[i][j])
        else:
            linha.append(0)
    print(linha)
print("Soma dos valores (d):", somaD)
input()
