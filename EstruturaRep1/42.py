faixa1 = faixa2 = faixa3 = faixa4 = 0

print("Digite números positivos (um por vez).")
print("Para encerrar, digite um número negativo.\n")

while True:
    num = int(input("Digite um número: "))

    if num < 0:
        break

    if 0 <= num <= 25:
        faixa1 += 1
    elif 26 <= num <= 50:
        faixa2 += 1
    elif 51 <= num <= 75:
        faixa3 += 1
    elif 76 <= num <= 100:
        faixa4 += 1

print("\nQuantidade de números em cada intervalo:")
print(f"[0 - 25]  : {faixa1}")
print(f"[26 - 50] : {faixa2}")
print(f"[51 - 75] : {faixa3}")
print(f"[76 - 100]: {faixa4}")
