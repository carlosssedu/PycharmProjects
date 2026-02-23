dia = int(input("Digite o dia do nascimento: "))
mes = int(input("Digite o mês do nascimento (1-12): "))
ano = int(input("Digite o ano do nascimento (com 4 dígitos): "))

meses_abrev = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]

meses_completo = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]

print("\nEscolha o formato da data:")
print("1 – Data simples. Ex.: 10/08/1990")
print("2 – Data abreviada. Ex.: 10/ago/1990")
print("3 – Data completa. Ex.: 10 de agosto de 1990")
opcao = int(input("Digite a opção (1, 2 ou 3): "))

if opcao == 1:
    print(f"{dia:02d}/{mes:02d}/{ano}")
elif opcao == 2:
    print(f"{dia:02d}/{meses_abrev[mes-1]}/{ano}")
elif opcao == 3:
    print(f"{dia} de {meses_completo[mes-1]} de {ano}")
else:
    print("Opção inválida!")
