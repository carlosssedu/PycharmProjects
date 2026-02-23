idade = int(input('Qual sua idade:'))

if 5 < idade <= 7:
    print ('Você é um nadador INFANTIL A')

elif 8 < idade <= 10:
    print ('Você é um nadador INFANTIL B')

elif 11 < idade <= 13:
    print ('Você é um nadador JUVENIL A')

elif 14 < idade <= 17:
    print ('Você é um nadador JUVENIL B' )

elif idade > 18:
    print ('Você é um nadador ADULTO')

else:
    print ('Você não se encaixa nas condições')

input()