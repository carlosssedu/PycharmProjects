def consumo():
    q=float(input('Quantos quilometros rodados: '))
    c=float(input('Quantos litros de combustível foi ultilizado:'))
    conta = q/c
    print(f'O consumo foi de {conta} km/l')

consumo()

def soma(a,b):#funcao com return, tem que colocar parametro especifico
    x = a + b
    return x #um resultado para usar dps

print(soma(5,8))

def soma():#fucao sem return, nao precisa colocar parametro, mas tudo que vc coloca tem que ter variavel fora da funcao..
    x = a + b
    print(f'a soma de {a} + {b} é {x}')

a = 5
b = 8

soma()