valor = float(input ('Qual o valor do produto:') )

print("Opções de pagamento:")
print(f"1 - À vista (8% de desconto)")
print(f"2 - Em 2 parcelas (4% de desconto)")
print(f"3 - Em 3 parcelas (sem desconto)")
print(f"4 - Em 4 parcelas (4% de acréscimo)")

opcao = int(input('Qual a opção de pagamento (1 a 4): '))

if opcao == 1:
    vistaOito = valor * 8 / 100

    print(f'O valor a vista com 8% de desconto é: {vistaOito:.2f}')

elif opcao == 2:
    duas = valor / 2 * (4 / 100)

    print(f'O valor em 2 parcelas e com 4% de desconto é é: {duas:.2f}')

elif opcao == 3:
    tres = valor / 3

    print(f'O valor em 3x sem desconto é:  {tres:.2f}')

elif opcao == 4:
    quatro = valor / 4 * (104 / 100)

    print(f'O valor em 4x com 4% de acréscimo é {quatro:.2f}')

else:
    print ('Opção Inválida!')

input()