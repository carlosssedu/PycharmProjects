notas = []
n = 0

while n != -1:
    n = float(input("Digite uma nota (-1 para sair): "))
    if n != -1:
        notas.append(n)

qtd = len(notas)

print("Notas na ordem informada:", notas)

print("Notas na ordem inversa:")
for i in range(qtd-1, -1, -1):
    print(notas[i])

soma = 0
for i in range(qtd):
    soma += notas[i]

media = soma / qtd

acima_media = 0
for i in range(qtd):
    if notas[i] > media:
        acima_media += 1

abaixo_7 = 0
for i in range(qtd):
    if notas[i] < 7:
        abaixo_7 += 1

print("Quantidade de notas:", qtd)
print("Soma das notas:", soma)
print("Média das notas:", media)
print("Quantidade acima da média:", acima_media)
print("Quantidade abaixo de 7:", abaixo_7)
print("Programa encerrado. Obrigado!")
