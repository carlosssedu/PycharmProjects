#A Amplitude amostral é uma médida de dispersão, ela é calculada como a diferença entre o valor máximo e o valor mínimo de uma amostra.
# Elabore um programa que leia um vetor de 10 posições inteiras e então mostre o valor máximo, o valor mínimo e a amplitude amostral
# do conjunto fornecido.

v = [0,0,0,0,0,0,0,0,0,0]
for i in range(len(v)):
    v[i] = int(input(f'Qual o valor(es):'))
    print(v)

valorMaximo = max(v)
valorMinimo = min(v)
amplitude = valorMaximo - valorMinimo
print(f'O valor máximo é: {valorMaximo}')
print(f'O valor mínimo é: {valorMinimo}')
print(f'A amplitude é: {amplitude}')

input()