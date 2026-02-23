num = int(input("Digite um número inteiro: "))

fatorial = 1
sequencia = ""

for i in range(num, 0, -1):
    fatorial *= i
    sequencia += str(i)
    if i > 1:
        sequencia += " * "

print(f"\nFatorial de: {num}")
print(f"{num}! = {sequencia} = {fatorial}")
