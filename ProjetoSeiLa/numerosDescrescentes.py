numero1 = int(input("Digite o primeiro número: "))

numero2 = int(input("Digite o segundo número: "))

numero3 = int(input("Digite o terceiro número: "))

numeros = [numero1, numero2, numero3]

numeros.sort(reverse=True)

print("Números em ordem decrescente:", numeros[0], numeros[1], numeros[2])

input()
