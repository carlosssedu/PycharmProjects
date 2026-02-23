m = []

print("Digite os elementos da matriz (linha por linha):")
for i in range(4):
    linha = []
    for j in range(4):
        valor = int(input(f"Elemento [{i}][{j}]: "))
        linha.append(valor)
    m.append(linha)
    print('matriz', m)

vetorMaiores = [m[0][0], m[0][1], m[0][2], m[0][3]]
print('vetor maior antes',vetorMaiores)

for j in range(4):  # coluna
    for i in range(1, 4):  # linha
        if m[i][j] > vetorMaiores[j]:
            vetorMaiores[j] = m[i][j]
print('vetor maior dps',vetorMaiores)

print("\nMatriz 4x4:")
for i in range(4):
    print(m[i])

print("\nVetor com os maiores valores por coluna:")
print(vetorMaiores)

soma = 0
for i in range(4):
    soma += vetorMaiores[i]

media = soma / 4

print(f"\nMédia aritmética dos maiores valores: {media:.2f}")
