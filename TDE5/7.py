#Dizemos que um número natural é triangular se ele é produto de três números naturais consecutivos.
# Exemplo: 120 é triangular, pois 4.5.6 = 120. Dado um inteiro não-negativo n, verificar se n é triangular

v = [0, 0, 0]

n = int(input('Digite um número: '))

i = 1
while i * (i + 1) * (i + 2) <= n:
    if i * (i + 1) * (i + 2) == n:
        v[0] = i
        v[1] = i + 1
        v[2] = i + 2
        break
    i += 1

# Verifica se o número da lista realmente multiplica para dar 'n'
if v[0] * v[1] * v[2] == n:
    print(f'{n} é triangular: {v[0]} × {v[1]} × {v[2]} = {n}')
else:
    print(f'{n} não é triangular.')

input()
