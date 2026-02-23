print("Digite os 11 dígitos do CPF (apenas números):")
cpf = []
for i in range(11):
    while True:
        try:
            d = int(input(f"Digite o {i+1}º dígito: "))
            if 0 <= d <= 9:
                cpf.append(d)
                break
            else:
                print("Digite um número entre 0 e 9.")
        except ValueError:
            print("Entrada inválida. Digite apenas números.")

soma = 0
for i in range(9):
    soma += cpf[i] * (10 - i)

resto = (soma * 10) % 11
if resto == 10:
    resto = 0

if resto != cpf[9]:
    print("CPF inválido (primeiro dígito verificador incorreto).")
else:

    soma = 0
    for i in range(10):
        soma += cpf[i] * (11 - i)

    resto = (soma * 10) % 11
    if resto == 10:
        resto = 0

    if resto != cpf[10]:
        print("CPF inválido (segundo dígito verificador incorreto).")
    else:
        cpf_formatado = "{}{}{}.{}{}{}.{}{}{}-{}{}".format(*cpf)
        print(f"CPF {cpf_formatado} é VÁLIDO ")
