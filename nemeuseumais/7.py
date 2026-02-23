l1 = int(input("Qual o tamanho do primeiro lado:"))
l2 = int(input("Qual o tamanho do segundo lado:"))
l3 = int(input("Qual o tamanho do terceiro lado:"))

if l1 + l2 > l3 or l1 + l3 > l2 or l2 + l3 > l1:
    if l1 == l2 == l3:
        print("Triângulo Equilátero (3 lados iguais) ")

    elif l1 == l2 != l3 or l1 == l3 != l2 or l2 == l3 != l1:
        print("Triângulo Isóceles (2 lados iguais)")

    else:
        print("Triângulo Escaleno (0 lados iguais)")
