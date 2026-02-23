#Escreva um programa que leia um vetor de números inteiros de 10 posições, aceitando apenas
#valores positivos. Modifique então o vetor de forma que, tenhamos primeiro todos os números pares,
#depois, os números impares. Mostre o vetor antes de depois da modificação

vetor = []

for i in range(10):
    while True:
        try:
            num = int(input(f"Digite o número {i+1} (positivo): "))
            if num > 0:
                vetor.append(num)
                break
            else:
                print("Por favor, insira um número positivo.")
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")

print("Vetor antes da modificação:", vetor)

pares = []
impares = []

for num in vetor:
    if num % 2 == 0:
        pares.append(num)
    else:
        impares.append(num)

vetor_modificado = pares + impares

print("Vetor depois da modificação:", vetor_modificado)
