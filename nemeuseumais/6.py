num1 = int(input("Qual é o primeiro número:"))
num2 = int(input("Qual é o segundo número:"))

conta = input("Qual operação matemática vamos usar (+,-,* ou /):")

if conta == "+":
    resp = num1 + num2
    print(f"Já que você escolheu soma, o resultado é {resp}")

elif conta == "-":
    resp = num1 + num2
    print(f"Já que você escolheu subtração, o resultado é {resp}")
    resp = num1 - num2

elif conta == "*":
    resp = num1 * num2
    print(f"Já que você escolheu multiplicação, o resultado é {resp}")

elif conta == "/":
    resp = num1 / num2
    print(f"Já que você escolheu divisão, o resultado é {resp}")

else:
    print("Valor inválido")




