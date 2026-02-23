idade = int(input('Qual sua idade:' ) )

if idade < 16:
    print ('Você não pode votar.')

elif 16 < idade < 18:
    print ('Você pode escolher se quer votar.')

elif 18 < idade < 65:
    print ('Você deve votar obrigatoriamente.')

else:
    print ('Você pode escolher se quer votar.')

input ()