##Leia dois valores reais do teclado, calcular e imprimir na tela:
# a) A soma destes valores
# b) O produto deles
# c) O quociente entre eles
v = [0,0]
for i in range (len(v)):
    v [i] = float(input(f'Qual número você quer escolher:'))
    print(v)
print(f'A soma dos valores é: {v[0] + v[1]:.1f}:')
print(f'O produto dos valores é: {v[0] * v[1]:.1f}')
print(f'O quociente dos valores é: {v[0] / v[1]:.1f}')

input()