m = []

nLinhas= int(input('Qual o numero de linhas:'))
nColunas= int(input('Qual o numero de colunas:'))


for i in range (nLinhas):
    linhasMatriz = []
    for j in range(nColunas):
        linhasMatriz.append(1)
    m.append(linhasMatriz)

for i in range(nLinhas):
    for j in range(nColunas):
        print(m[i][j], end=' ')
    print()

print(f'Com função:')

def criar_matriz(linhas, colunas):
    matriz = []
    for i in range(linhas):
        linha = []
        for j in range(colunas):
            linha.append(1)
        matriz.append(linha)
    return matriz

n_linhas = int(input('Qual o número de linhas: '))
n_colunas = int(input('Qual o número de colunas: '))

m = criar_matriz(n_linhas, n_colunas)

for i in range(n_linhas):
    for j in range(n_colunas):
        print(m[i][j], end=' ')
    print()
