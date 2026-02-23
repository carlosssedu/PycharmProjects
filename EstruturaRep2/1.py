massa = float(input("Digite a massa inicial (g): "))
tempo = 0

while massa >= 0.5:
    massa /= 2
    tempo += 50

print(f"Massa final: {massa:.2f} g")
print(f"Tempo necessário: {tempo} segundos")
