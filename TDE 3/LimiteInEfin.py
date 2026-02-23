li = int(input(f'Qual o limite inicial:') )
lf = int(input(f'Qual o limite final:') )

numero = li + 1
while numero % 3 != 0 and numero < lf:
    numero += 1

while numero < lf:
    print(numero)
    numero += 3

input()
