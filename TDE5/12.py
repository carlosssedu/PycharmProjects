# Construa um programa que sugira uma aposta de Mega-Sena ou seja, um algoritmo que gera e mostra
# um conjunto de 6 números aleatórios entre [1, 60] sem repetição. Em seguida, obtenha a aposta do
# usuário (sem repetição) e indique quantos acertos ele teve.

import random

aposta_gerada = random.sample(range(1, 61),6)

usuario = []
print("Digite 6 números diferentes entre 1 e 60:")

while len(usuario) < 6:
    numero = int(input(f"Digite o {len(usuario) + 1}º número: "))
    if numero < 1 or numero > 60:
        print("Número inválido! Tente novamente.")
    elif numero in usuario:
        print("Número repetido! Tente novamente.")
    else:
        usuario.append(numero)

acertos = len([n for n in usuario if n in aposta_gerada])

print("\nAposta gerada:", aposta_gerada)
print("Sua aposta:", usuario)
print(f"Você acertou {acertos} número(s).")

input()
