n = int(input("Quantas notas você deseja informar: "))

soma = 0
notas = []

for i in range(1, n + 1):
    nota = float(input(f"Digite a {i}ª nota: "))
    notas.append(nota)
    soma += nota 

media = soma / n

print(f"\nNotas: {notas}")
print(f"Média aritmética = {media:.2f}")
