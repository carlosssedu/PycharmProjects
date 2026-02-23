import random

resultados = [random.randint(1, 6) for _ in range(100)]
contagem = [resultados.count(i) for i in range(1, 7)]

print("Resultados dos lançamentos (100 vezes):")
for i, qtd in enumerate(contagem, start=1):
    print(f"Face {i}: {qtd} vezes")
