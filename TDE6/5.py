import random

matriz = []
for i in range(15):
    linha = []
    for j in range(7):
        linha.append(random.randint(10, 99))
    matriz.append(linha)

print("Matriz original:")
for linha in matriz:
    print(linha)

todosNumeros = []
for i in range(15):
    for j in range(7):
        todosNumeros.append(matriz[i][j])

pares = [x for x in todosNumeros if x % 2 == 0]
impares = [x for x in todosNumeros if x % 2 != 0]
ordenado = pares + impares

indice = 0
for i in range(15):
    for j in range(7):
        matriz[i][j] = ordenado[indice]
        indice += 1

print("\nMatriz modificada (pares primeiro, depois ímpares):")
for linha in matriz:
    print(linha)
input()
