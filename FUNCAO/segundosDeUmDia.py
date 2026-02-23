#Implemente uma função capaz de calcular o número de segundos de um dia e imprime o resultado na tela.

def SegundosDia():
    dia = int(input('Quantos dias:'))
    segundos = dia * 86400
    print(f'{dia} dia(s) tem {segundos} segundos')

SegundosDia()