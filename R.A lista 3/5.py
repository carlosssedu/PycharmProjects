viagem = input("Deseja viajar para onde:\nNorte(n)\nNordeste(ne)\nCentro Oeste(c)\nSul(s)\nQual opção você irá querer:")
ida_volta = input("A viagem será de ida e volta:\nSim(s)\nNao(n)\n Qual será a opção:")

if viagem == "n":
    if ida_volta == "s":
        print("O valor será de 900 R$")
    else:
        print("O valor será de 500 R$")

if viagem == "ne":
    if ida_volta == "s":
        print("O valor será de 650 R$")
    else:
        print("O valor será de 350 R$")

if viagem == "c":
    if ida_volta == "s":
        print("O valor será de 600 R$")
    else:
        print("O valor será de 350 R$")

if viagem == "s":
    if ida_volta == "s":
        print("O valor será de 550 R$")
    else:
        print("O valor será de 300 R$")
