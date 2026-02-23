nota1 =float(input("Qual a primeira nota:"))
nota2 =float(input("Qual a segunda nota:"))
nota3 =float(input("Qual a terceira nota:"))
nota4 =float(input("Qual a quarta nota:"))

falta = int(input("Quantas faltas:"))

if (nota1 + nota2 + nota3 + nota4) / 4 < 7 and falta > 10:
    print("Você reprovou porque sua média está abaixo de 7 e porque teve menos que 75% de frequência")

elif falta > 10:
    print("Você reprovou porque teve menos que 75% de frequência")

elif (nota1 + nota2 +nota3 + nota4) / 4 < 7 :
    print("Você reprovou por causa da média abaixo de 7")

else:
    print("Você foi aprovado")