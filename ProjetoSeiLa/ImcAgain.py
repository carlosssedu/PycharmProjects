peso = float (input ('Qual seu peso (kg):' ) )

altura = float (input ('Qual sua altura (m):') )

imc = peso / (altura * altura)

if imc < 18.5:
    print ('Seu imc está abaixo de 18,5, logo um caso abaixo do peso')

elif 18.5 < imc < 25:
    print ('Seu imc está entre 18,5 e 25,logo um caso no peso normal')

elif 25 < imc < 30:
    print ('Seu imc está entre 25 e 30, logo um caso acima do peso')

else:
    print ('Seu imc está acima de 30, logo um caso de obesidade')

input ()