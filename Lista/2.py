numeros = []
for i in range(10):
    n = float(input("Digite um número: "))
    numeros.append(n)

print("Ordem inversa:")
for i in range(9, -1, -1):
    print(numeros[i])
