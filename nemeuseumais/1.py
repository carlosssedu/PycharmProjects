num1 = int(input("Qual é o primeiro número:"))
num2 = int(input("Qual é o segundo número:"))

if num1 > num2 and num1 != num2:
    resp = num1 - num2
    print(f"Já que o primeiro número é maior, a subtração dos resultados é: {resp} ")
else:
    resp = num1 + num2
    print(f"Já que o segundo número é maior, a soma dos resultados é: {resp}")