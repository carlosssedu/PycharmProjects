sexo = input(f"Qual seu sexo (h/m): ")
altura = float(input(f"Qual sua altura:"))

if sexo == "h":

    idealh = (72.7 * altura) - 58
    print(f"seu peso ideal como homem é {idealh:.1f}")

if sexo == "m":
    idealm = (62.1 * altura) - 44.7
    print(f"seu peso ideal como mulher é {idealm}:.1f ")

