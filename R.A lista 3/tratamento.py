while True:
    try:
        num = int(input("Digite um número inteiro entre 1 e 5:"))
        if 1 <= num <= 5:
            break
        else:
            print(f"O número {num} está inválido, o número deve estar entre 1 e 5")
    except ValueError:
        print(f"Valor inválido")
print(f"o número {num} é válido, pois está entre 1 e 5")
