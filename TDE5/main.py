v = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
v[4] = 6
print(v[0] + v[9] * v[4] * len(v))

print(len(v))
indice = 0
while indice<len(v):
    print(v[indice])
    indice +=1

vetor = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
for i in range(len(vetor)):
    vetor[i] = int(input(f'entre com o valor:'))
print(vetor)

for i in range(len(vetor)):
    print(f'O valor da posicão {i} é: {vetor[i]}')