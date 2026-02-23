peso = float(input("Qual seu peso (Kg):"))
altura = float(input("Qual sua altura (m):"))

imc = peso / altura ** 2

if imc < 18.5:
    print(f"Seu imc é de {imc:.2f} e está abaixo do peso, pois está abaixo de 18,5")

elif 18.5 < imc < 25:
    print(f"seu imc é de {imc:.2f} e é um peso normal, pois está entre 18,5 e 25")

elif 25 < imc < 30:
    print(f"seu imc é de {imc:.2f} e está acima do peso, pois está entre 25 e 30")
else:
    print(f"seu imc é de {imc:.2f} e é de obesidade, pois seu peso está acima dos 30")