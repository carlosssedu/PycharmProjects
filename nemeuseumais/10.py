deducao_dependente = 189.59

# Entrada de dados
renda_mensal = float(input("Informe sua renda mensal (R$): "))
num_dependentes = int(input("Informe o número de dependentes: "))
pensao_alimenticia = float(input("Informe o valor da pensão alimentícia (R$): "))
outras_deducoes = float(input("Informe outras deduções (R$): "))

total_deducoes = (deducao_dependente * num_dependentes) + pensao_alimenticia + outras_deducoes
base_calculo = renda_mensal - total_deducoes

if base_calculo < 0:
    base_calculo = 0

if base_calculo <= 1903.98:
    aliquota = 0.0
    faixa = "Faixa 1"
elif base_calculo <= 2826.65:
    aliquota = 0.075
    faixa = "Faixa 2"
elif base_calculo <= 3751.05:
    aliquota = 0.15
    faixa = "Faixa 3"
elif base_calculo <= 4664.68:
    aliquota = 0.225
    faixa = "Faixa 4"
else:
    aliquota = 0.275
    faixa = "Faixa 5"

imposto = base_calculo * aliquota

aliquota_efetiva = (imposto / base_calculo) if base_calculo > 0 else 0


print("\n RESULTADO")
print(f"Base de cálculo: R$ {base_calculo:.2f}")
print(f"Imposto a pagar: R$ {imposto:.2f}")
print(f"Faixa: {faixa} | Alíquota: {aliquota*100:.1f}%")
print(f"Alíquota efetiva: {aliquota_efetiva*100:.2f}%")
