dia = int(input("Digite o dia: "))
mes = int(input("Digite o mês: "))
ano = int(input("Digite o ano (com 4 dígitos): "))
hora = int(input("Digite a hora: "))
minuto = int(input("Digite os minutos: "))
segundo = int(input("Digite os segundos: "))

print("\nO que você deseja acrescentar?")
print("1 – Segundos")
print("2 – Minutos")
print("3 – Horas")
print("4 – Dias")
print("5 – Meses")
print("6 – Anos")

opcao = int(input("Digite a opção (1 a 6): "))
quantidade = int(input("Digite a quantidade a acrescentar: "))

if ano % 4 != 0:
    e_bissexto = False
elif ano % 100 != 0:
    e_bissexto = True
elif ano % 400 == 0:
    e_bissexto = True
else:
    e_bissexto = False


dias_mes = [31, 29 if e_bissexto else 28, 31, 30, 31, 30,
            31, 31, 30, 31, 30, 31]

if opcao == 1:
    segundo += quantidade
elif opcao == 2:
    minuto += quantidade
elif opcao == 3:
    hora += quantidade
elif opcao == 4:
    dia += quantidade
elif opcao == 5:
    mes += quantidade
elif opcao == 6:
    ano += quantidade
else:
    print("Opção inválida!")

while segundo >= 60:
    segundo -= 60
    minuto += 1

while minuto >= 60:
    minuto -= 60
    hora += 1

while hora >= 24:
    hora -= 24
    dia += 1

while True:
    if ano % 4 != 0:
        eh_bissexto = False
    elif ano % 100 != 0:
        eh_bissexto = True
    elif ano % 400 == 0:
        eh_bissexto = True
    else:
        eh_bissexto = False

    dias_mes = [31, 29 if eh_bissexto else 28, 31, 30, 31, 30,
                31, 31, 30, 31, 30, 31]

    if mes > 12:
        mes -= 12
        ano += 1
    elif dia > dias_mes[mes - 1]:
        dia -= dias_mes[mes - 1]
        mes += 1
        if mes > 12:
            mes = 1
            ano += 1
    else:
        break

print(f"\nNova data: {dia:02d}/{mes:02d}/{ano} {hora:02d}:{minuto:02d}:{segundo:02d}")
