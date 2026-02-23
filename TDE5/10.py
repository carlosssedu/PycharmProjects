#Desenvolva um programa que leia 10 números inteiros e armazene-os em um vetor chamado vLido.
# Depois, crie dois outros vetores: vPares, contendo somente os números pares de vLido, e vImpares
# contendo somente os números ímpares de vLido. Os vetores vPares e vLido não deverão conter zeros. Mostre então os três vetores

v = [0,0,0,0,0,0,0,0,0,0]
par = []
impar = []
for i in range(len(v)):
    v[i] = int(input(f'Qual o valor(es):'))
    print(v)
    if v[i] != 0:
        if v[i] % 2 == 0:
            par.append(v[i])


        else:
            impar.append(v[i])


print(f'\nVetor lido:", {v}')
print(f'Números pares: {par}')
print(f' Números ímpares: {impar}')

input()
