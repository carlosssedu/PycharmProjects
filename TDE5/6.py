# Ler 4 números inteiros e calcular a soma dos que forem par#
v= [0,0,0,0]
par = []
for i in range(len(v)):
    v[i] = int(input('Qual o núemro:'))
    print(v)
    if v [i] % 2 == 0:
        par.append(v[i])

        print(par)
conta = 0
for j in par:
    conta += j



print(f'A soma dos pares é: {conta}')

input()



