binario = input("Digite um número em binário: ")

decimal = 0
potencia = 1

for i in range(len(binario) - 1, -1, -1):
    digito = int(binario[i])
    decimal += digito * potencia
    potencia *= 2

print(f"Decimal: {decimal}")

