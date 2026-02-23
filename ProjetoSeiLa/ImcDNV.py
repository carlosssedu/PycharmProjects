peso = float (input ('Qual seu peso (kg):' ) )

altura = float (input ('Qual sua altura (m):') )

imc = peso / (altura * altura)

if imc >= 18.5 and imc <25:
    print(f'Seu IMC é {imc}, e está na faixa normal')

else:
    massa_maxima = 24.9 * (altura * altura)
    print( f'Seu IMC não está na faixa normal. Para atingir o IMC máximo normal (24.9), seu peso deveria ser no máximo: {massa_maxima:.2f} kg')

input ()