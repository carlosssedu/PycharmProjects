ano = int(input('Qual ano você nasceu:') )

ano2023 = 2023 - ano

print ('você tem', ano2023, 'anos em 2023' )
if ano2023 < 18:
    print ('Você não pode tirar carteira de motorista')

else:
    print ('Você pode tirar carteira de motorista')

input()