soma = 0

contador = 0

entrada = 0

while entrada != -1:
    entrada = float(input('Quais os números:'))
    if entrada != -1:
        soma = soma + entrada
        contador += 1

print (f'A média é: {soma / contador:.2f}')

input()