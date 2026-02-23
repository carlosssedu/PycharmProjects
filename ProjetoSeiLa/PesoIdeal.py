altura = float (input('Qual sua altura:'))

genero = int(input('1 (masculino) ou 2 (feminino):') )

if genero == 1:

    pesoIdeal = (72.7 * altura) -58
    print (f'Seu peso ideal é: {pesoIdeal}')

elif genero == 2:

    pesoIdeal = (62.1 * altura) -44.7
    print (f'Seu peso ideal é: {pesoIdeal}')

else:
    print ('Sexo inválido')

input()


