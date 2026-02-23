salario = int(input("Qual o seu salário:"))

if salario < 5000:
    abono = (salario * 12) + (salario *0.15)
    print(f"O valor do abono de fim de ano é: {abono}")

else:
    abono = (salario * 12) + (salario * 0.10)
    print(f"O valor do abono de fim de ano é: {abono}")