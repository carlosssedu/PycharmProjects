ano_atual = 2025
nascimento = int(input("Qual o seu ano de nascimento:"))
idade = ano_atual - nascimento
resp = input("Você já fez aniversário (S/N):")

if resp == "N":
    idade -= 1
    print (f"Que pena")

if resp == "S":
    print(f"Aonde vai ser a festa?")

