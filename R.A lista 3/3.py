while True:
    try:

        jogador1 = input("Jogador 1: par ou ímpar (p para par e i para ímpar):")
        jogador2 = input("Jogdador 2: par ou ímpar (p para par e i para ímpar):")
        if (jogador1 == "p" or jogador1 == "i") and (jogador2 == "p" or jogador2 == "i") and (jogador1 != jogador2):


            break

        else:
            print("Jogada inválida")
    except ValueError:
        print(f"Uma das jogadas ou as duas estão inválidas, (use p para par e i para ímpar)")
jogada1 = int(input("Jogdaor 1: escolha um número:"))
jogada2 = int(input("Jogador 2: escolha um número:"))
soma = jogada1 + jogada2
if soma % 2 == 0 and jogador1 == "p":
   print(f"O jogador 1 ganhou, pois {soma} é par")

elif soma % 2 != 0 and jogador1 == "p" :
   print(f"O jogador 2 ganhou, pois {soma} é ímpar")