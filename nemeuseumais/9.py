print("CAIXA ELETRÔNICO")

valor = int(input("Digite o valor para saque (mínimo R$10,00 / máximo R$6.000,00): "))

if valor < 10 or valor > 6000:
    print("Valor fora dos limites permitidos!")
else:
    restante = valor

    n200 = restante // 200
    restante = restante % 200

    n100 = restante // 100
    restante = restante % 100

    n50 = restante // 50
    restante = restante % 50

    n10 = restante // 10
    restante = restante % 10

    n5 = restante // 5
    restante = restante % 5

    n2 = restante // 2
    restante = restante % 2

    m1 = restante // 1

    print("\n Distribuição das notas/moedas ")
    if n200 > 0:
        print(f"{n200} x nota de R$ 200,00")
    if n100 > 0:
        print(f"{n100} x nota de R$ 100,00")
    if n50 > 0:
        print(f"{n50} x nota de R$ 50,00")
    if n10 > 0:
        print(f"{n10} x nota de R$ 10,00")
    if n5 > 0:
        print(f"{n5} x nota de R$ 5,00")
    if n2 > 0:
        print(f"{n2} x nota de R$ 2,00")
    if m1 > 0:
        print(f"{m1} x moeda de R$ 1,00")

    print("\nSaque realizado com sucesso!")
