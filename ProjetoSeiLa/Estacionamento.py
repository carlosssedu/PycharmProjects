def calcularValorEstacionamento(minutos):

    valorMinimo = 8.00

    valorPor15min = 1.50

    if minutosUsados <= 60:
        print(f'Valor mínimo foi R$ {valorMinimo: .2f}')

    else:
        minutosExtras = minutos - 60
        fracao = -(- minutosExtras // 15)  # Arrendondar a divisão para cima
        valorTotal = valorMinimo + (fracao * valorPor15min)
        print(f'O valor fracionado foi R$ {valorTotal: .2f}')

minutosUsados = int(input('Quantos minutos você ficou estacionado: '))

print (calcularValorEstacionamento(minutosUsados))

input ()