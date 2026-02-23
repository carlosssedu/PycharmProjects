num = int(input("Digite um número decimal: "))
hexadecimal = ""

hexdig = "0123456789ABCDEF"

while num > 0:
    resto = num % 16
    hexadecimal = hexdig[resto] + hexadecimal
    num //= 16

print("Hexadecimal:", hexadecimal)
