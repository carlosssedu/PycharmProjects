a = float(input("Digite o coeficiente a:"))
b = float(input("Digite o coeficiente b:"))
c = float(input("Digite o coeficiente c:"))

delta = b**2 - (4 *a*c)

if delta < 0:
    print("A equação nao tem raízes ")

elif delta == 0:
    x = -b / (2*a)
    print(f"A raiz da equação é {x:.2f}")

else:
    x1 = (-b + delta ** 0.5) / (2 * a)
    x2 = (-b - delta ** 0.5) / (2 * a)
    print(f"As raízes da equação são {x1:.2f} e {x2:.2f}")