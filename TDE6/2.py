m = []

print("Digite os elementos da matriz 3x3 (linha por linha):")
for i in range(3):
    linha = []
    for j in range(3):
        valor = int(input(f"Elemento [{i}][{j}]: "))
        linha.append(valor)
    m.append(linha)

multiplicacao = int(input("\nDigite o número para multiplicar a matriz: "))

matrizResultado = []
for i in range(3):
    linhaResultado = []
    for j in range(3):
        linhaResultado.append(m[i][j] * multiplicacao)
    matrizResultado.append(linhaResultado)

print("\nMatriz original:")
for i in range(3):
    print(m[i])

print(f"\nMatriz resultante após multiplicação pelo número {multiplicacao}:")
for i in range(3):
    print(matrizResultado[i])
input()