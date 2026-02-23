import math

numero = int (input('Qual o número:') )

if numero < 0:
    print ('Número Inválido')

raizQuadrada = math.sqrt (numero)

print (f'A raiz quadrada de {numero} é {raizQuadrada}')

input()