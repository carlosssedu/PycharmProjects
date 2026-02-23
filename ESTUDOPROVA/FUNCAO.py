def calcula_media(notas):
    soma = 0
    quantidade = 0

    for nota in notas:
        soma += nota
        quantidade += 1

    media = soma / quantidade
    return media

notas = []
quantidade_notas = int(input("Quantas notas você vai digitar: "))

for i in range(quantidade_notas):
    nota = float(input(f"Digite a nota {i + 1}: "))
    notas.append(nota)

media_final = calcula_media(notas)
print(f"Média do aluno:", media_final)



