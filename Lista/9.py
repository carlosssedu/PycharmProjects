vetor = []
soma_quadrados = 0

for i in range(10):
    n = int(input("Digite um número: "))
    vetor.append(n)
    soma_quadrados += n * n

print("Soma dos quadrados:", soma_quadrados)
