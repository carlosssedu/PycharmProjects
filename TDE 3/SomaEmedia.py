soma = 0
contador = 0

while contador < 10:
    numero = int(input(f"Digite o {contador + 1}º número: "))
    soma += numero
    contador += 1
    media = soma / 10

print (f'A soma dos números é: {soma}')
print (f'A média dos  números é: {media}')

input()
