kg = float (input('Qual seu peso (kg):'))

quilograma = 2.20462262

if 161 < quilograma <= 168:
    print (f'Categoria Super-médio, {kg * quilograma:.2f} lb')

elif 169 < quilograma <= 175:
    print (f'Categoria Meio-pesado, {kg * quilograma:.2f} lb')

elif 176 < quilograma <= 200:
    print (f'Categoria Cruzador, {kg * quilograma:.2f} lb')

elif quilograma < 201:
    print (f'Categoria Peso-pesado, {kg * quilograma:.2f} lb')

else:
    print (f'Categoria inferior a Super-médio')

input()