#Construa a tabela de multiplicação de 1 a 10 utilizando apenas um laço de repetição.
for i in range(1, 101):
    a= ( i - 1 ) // 10 + 1
    b= (i-1) % 10 + 1
    print(f'{a} * {b} = {a * b}')
    if b == 10:
        print()
input()