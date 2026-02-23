def criarMatriz(linhas,colunas,valor):
    m = []
    for i in range(linhas):
        linhasMatriz = []
        for j in range(colunas):
            linhasMatriz.append(valor)
        m.append(linhasMatriz)

    for i in range(linhas):
        for j in range(colunas):
            print(m[i][j], end=' ')
        print()





linhas = int (input('Quantas linhas:'))
colunas = int (input('Quantas colunas:'))
valor = int(input('Qual o número que vai estar na matriz:'))

criarMatriz(4,5,8)

print(f'-----------------------------------------------------------------------------')
m = []
for i in range(linhas):
    linhaMatriz= []
    for j in range(colunas):
        linhaMatriz.append(valor)
    m.append(linhaMatriz)

for i in range(linhas):
    for j in range(colunas):
        print(m[i][j], end=' ')
    print()



print("\nSoma de cada coluna:")
for j in range(colunas):
    soma_coluna = 0
    for i in range(linhas):
        soma_coluna += m[i][j]
    print(f"Coluna {j + 1}: {soma_coluna}")
