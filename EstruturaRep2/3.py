pontos_vitoria = int(input("Quantos pontos para vencer: "))
pontos1 = pontos2 = 0
opcoes = ["pedra", "papel", "tesoura"]

while pontos1 < pontos_vitoria and pontos2 < pontos_vitoria:
    j1 = input("Jogador 1 (pedra/papel/tesoura): ")
    j2 = input("Jogador 2 (pedra/papel/tesoura): ")

    if j1 == j2:
        print("Empate!")
    elif (j1 == "pedra" and j2 == "tesoura") or \
         (j1 == "tesoura" and j2 == "papel") or \
         (j1 == "papel" and j2 == "pedra"):
        pontos1 += 1
        print("Jogador 1 marcou ponto!")
    else:
        pontos2 += 1
        print("Jogador 2 marcou ponto!")

    print(f"Placar: J1 {pontos1} x {pontos2} J2")

if pontos1 > pontos2:
    print("Jogador 1 venceu!")
else:
    print("Jogador 2 venceu!")
