num = int(input("Digite um número inteiro positivo: "))

if num < 0:
    print("Número inválido! Digite apenas números positivos.")
else:
    invertido = 0
    temp = num
    while temp > 0:
        digito = temp % 10
        invertido = invertido * 10 + digito
        temp //= 10

    print(f"Número original: {num}")
    print(f"Número invertido: {invertido}")
