valor = float(input("Qual o valor da etiqueta:"))
condicao_pagamento = int(input("Qual a condicao de pagamento: \n1: à vista no dinheiro com 10% de desconto\n2: à vista no cartão com 15% de desconto\n3: Em duas vezes, preço normal, sem juros\n4: Em duas vezes, preço com juros de 10%\n Escolha uma opção: "))

if condicao_pagamento == 1:
    print(f"Resultado deu {valor * 0.9:.2f}")

if condicao_pagamento == 2:
    print(f"Resultado deu {valor * 0.85:.2f} ")

if condicao_pagamento == 3:
    print(f"Resultado deu 2 vezes de {(valor / 2 ):.2f} ")

if condicao_pagamento == 4:
    print(f"Resultado deu  duas vezes de {(valor / 2 ) * 1.1:.2f} ")