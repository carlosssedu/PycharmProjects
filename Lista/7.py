numeros = []
soma = 0
multiplicacao = 1

for i in range(5):
    n = int(input("Digite um número: "))
    numeros.append(n)
    soma += n
    multiplicacao *= n

print("Números:", numeros)
print("Soma:", soma)
print("Multiplicação:", multiplicacao)
