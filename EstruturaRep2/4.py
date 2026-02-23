numeros = []
for i in range(5):
    n = int(input(f"Digite o {i+1}º número: "))
    numeros.append(n)

numeros.sort()
print("Números em ordem crescente:", numeros)
