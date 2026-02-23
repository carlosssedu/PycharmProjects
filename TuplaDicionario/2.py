ano_luz = {
    "pc": 0.31,
    "al": 1,
    "ae": 63241.09,
    "ml": 525960.23,
    "sl": 31557609.92
}

unidades = ["Parsec (pc)", "Ano-Luz (al)", "Unidade Astronômica (ae)", "Minuto-Luz (ml)", "Segundo-Luz (sl)"]

while True:
    print("\n UNIDADES DE CONVERSÃO ")
    for unidade in unidades:
        print(unidade)


    try:
        valor = float(input("\nValor a ser convertido (0 para sair): "))
    except ValueError:
        print("Digite um número válido!")
        continue

    if valor == 0:
        print("Encerrando o programa...")
        break

    origem = input("Converter de (pc/al/ae/ml/sl): ").lower()
    destino = input("Converter para (pc/al/ae/ml/sl): ").lower()

    if origem not in ano_luz or destino not in ano_luz:
        print("Unidade inválida!")
        continue

    valor_em_al = valor * ano_luz[origem]
    convertido = valor_em_al / ano_luz[destino]

    print(f"Conversão: {valor} {origem} = {convertido:.4f} {destino}")
