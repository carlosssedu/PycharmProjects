divida = float(input("Digite o valor da dívida: "))

print("\nValor da Dívida | Valor dos Juros | Parcelas | Valor da Parcela")

for parcelas, juros in [(1,0),(3,10),(6,15),(9,20),(12,25)]:
    juros_valor = divida * juros / 100
    total = divida + juros_valor
    parcela = total / parcelas
    print(f"R$ {total:.2f}      R$ {juros_valor:.2f}        {parcelas}        R$ {parcela:.2f}")
