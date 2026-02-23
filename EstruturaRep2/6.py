nome = input("Digite seu nome completo: ")

primeiro = ""
i = 0
while i < len(nome) and nome[i] != " ":
    primeiro += nome[i]
    i += 1

ultimo = ""
i = len(nome) - 1
while i >= 0 and nome[i] == " ":
    i -= 1

fim = i
while i >= 0 and nome[i] != " ":
    i -= 1
inicio = i + 1

for j in range(inicio, fim + 1):
    ultimo += nome[j]

print(f"Primeiro nome: {primeiro}")
print(f"Último nome: {ultimo}")

