def area(larg,comp):
    a = larg * comp
    print(f'A área {larg} x {comp} é: {a} m2')


l=float(input('Qual a largura(m):'))
c=float(input('Qual o comprimento(m)'))
area(l,c)

def area():
    a = l * c
    print(f'A área {l} x {c} é: {a} m2 v2')

area()

def area(larg,comp):
    a = larg * comp
    return a
print(f'A área é {area(8,9)}')








