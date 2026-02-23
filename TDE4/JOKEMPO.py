import random
#LIBRARY ^^

#TÍTULO
print('====JOKENPÔ====')

# ESCOLHA DO MODO
escolha = int(input('Humano x Humano\nEscreva 1:\nHumano x Máquina\nEscreva 2:\nMáquina x Máquina\nEscreva 3:'))

continuar = 0
## Humano x humano
if escolha == 1:

    # PLACAR
    contador1 = 0
    contador2 = 0

    while continuar != 2:

        #ESCOLHA DA JOGADA
        x = int(input('Jogador 1,escolha:\n1-Pedra\n2-Papel\n3-Tesoura\n'))
        escolha1 = x

        y = int(input('Jogador 2,escolha:\n1-Pedra\n2-Papel\n3-Tesoura\n'))
        escolha2 = y

        #MOSTRA ESCOLHA DE CADA JOGADOR ANTES DO RESULTADO
        print('JOGADOR 1: {}\nJOGADOR 2: {}'.format(x, y))

        #EMPATE GLOBAL
        if escolha1 == escolha2:
            print('Empate')
            print('\nJogador 1: {}\nJogador 2: {}'.format(contador1, contador2))

        #Pedra x Papel | Papel x Pedra
        if escolha1 == 1 and escolha2 == 2:
            print('JOGADOR 2 GANHOU')
            contador2 +=1
            print('\nJogador 1: {}\nJogador 2: {}'.format(contador1, contador2))

        if escolha1 == 2 and escolha2 == 1:
            print('JOGADOR 1 GANHOU')
            contador1 +=1
            print('\nJogador 1: {}\nJogador 2: {}'.format(contador1, contador2))

        #Pedra x Tesoura | Tesoura x Pedra
        if escolha1 == 1 and escolha2 == 3:
            print('JOGADOR 1 GANHOU')
            contador1 += 1
            print('\nJogador 1: {}\nJogador 2: {}'.format(contador1, contador2))

        if escolha1 == 3 and escolha2 == 1:
            print('JOGADOR 2 GANHOU')
            contador2 += 1
            print('\nJogador 1: {}\nJogador 2: {}'.format(contador1, contador2))

        #Papel x Tesoura | Tesoura x Papel
        if escolha1 == 2 and escolha2 == 3:
            print('JOGADOR 2 GANHOU')
            contador2 += 1
            print('\nJogador 1: {}\nJogador 2: {}'.format(contador1, contador2))

        if escolha1 == 3 and escolha2 == 2:
            print('JOGADOR 1 GANHOU')
            contador1 += 1
            print('\nJogador 1: {}\nJogador 2: {}'.format(contador1, contador2))

        #SAIR OU CONTINUAR

        continuar = int(input('Deseja continuar?\nSIM[1]\nNÃO[2]\n'))
        if continuar == 2:
            print('\nJogador 1: {}\nJogador 2: {}\nObrigado por jogar!\nEste projeto foi feito por:\nCarlos Aguiar\nEduardo Chechin\nEduardo dos Reis\nGustavo Fagundes'.format(contador1, contador2))

## Humano x Computador

if escolha == 2:
    # Score
    contador1 = 0
    contador2 = 0

    while continuar != 2:
        # * Randomizar através do import da blibioteca*
        varX = random.choice([1, 2, 3])
        # Entrada da escolha do jogador
        varY = int(input('Jogador, escolha:\n1-Pedra\n2-Papel\n3-Tesoura\n'))

    #mostra jogada do BOT
        if varX == 1:
            print("Computador: Pedra")
        elif varX == 2:
            print("Computador: Papel")
        elif varX == 3:
            print("Computador: Tesoura")

        # Em caso de empate
        if varX == varY:
            print('EMPATE')
            print('\nComputador: {}\nJogador: {}'.format(contador1, contador2))
            # Se não der empate, rodar as possibilidades
        else:
            if varX == 1 and varY == 2:
                print('VITÓRIA DO JOGADOR')
                contador2 += 1
                print('\nComputador: {}\nJogador: {}'.format(contador1, contador2))
            elif varX == 2 and varY == 1:
                print('VITÓRIA DO COMPUTADOR')
                contador1 += 1
                print('\nComputador: {}\nJogador: {}'.format(contador1, contador2))
            elif varX == 3 and varY == 1:
                print('VITÓRIA DO JOGADOR')
                contador2 += 1
                print('\nComputador: {}\nJogador: {}'.format(contador1, contador2))
            elif varX == 1 and varY == 3:
                print('VITÓRIA DO COMPUTADOR')
                contador1 += 1
                print('\nComputador: {}\nJogador: {}'.format(contador1, contador2))
            elif varX == 2 and varY == 3:
                print('VITÓRIA DO JOGADOR')
                contador2 += 1
                print('\nComputador: {}\nJogador: {}'.format(contador1, contador2))
            elif varX == 3 and varY == 2:
                contador1 += 1
                print('\nComputador: {}\nJogador: {}'.format(contador1, contador2))
                print('VITÓRIA DO COMPUTADOR')
        continuar = int(input('Deseja continuar?\nSIM[1]\nNÃO[2]\n'))
        if continuar == 2:
            print(
                '\nBot: {}\nPlayer: {}\nObrigado por jogar!\nEste projeto foi feito por:\nCarlos Aguiar\nEduardo Chechin\nEduardo dos Reis\nGustavo Fagundes'.format(contador1, contador2))

## Computador x Computador

if escolha == 3:

    # * Score*
    contador1 = 0
    contador2 = 0

    # * se for diferente de 2 rodar o progama*
    while continuar != 2:

        pedra = "PEDRA"
        papel = "PAPEL"
        tesoura = "TESOURA"

        # Randomizar
        varX = random.choice([pedra, papel, tesoura])
        varY = random.choice([papel, pedra, tesoura])

        #Mostra escolha dos computadores3

        print('       COMPUTADOR 1: {}\n       COMPUTADOR 2: {}'.format(varX, varY))

        # * Empate entre as váriaveis
        if varX == varY:
            print('EMPATE')
            print('\nComputador 1: {}\nComputador 2: {}'.format(contador1, contador2))
        else:

            # Se não der empate, rodar as possibilidades

            if varX == pedra and varY == papel:
                print('VITÓRIA DO COMPUTADOR 2')
                contador2 += 1
                print('\nComputador 1: {}\nComputador 2: {}'.format(contador1, contador2))
            elif varX == papel and varY == pedra:
                print('VITÓRIA DO COMPUTADOR 1')
                contador1 += 1
                print('\nComputador 1: {}\nComputador 2: {}'.format(contador1, contador2))
            elif varX == tesoura and varY == pedra:
                print('VITÓRIA DO COMPUTADOR 2')
                contador2 += 1
                print('\nComputador 1: {}\nComputador 2: {}'.format(contador1, contador2))
            elif varX == pedra and varY == tesoura:
                print('VITÓRIA DO COMPUTADOR 1')
                contador1 += 1
                print('\nComputador 1: {}\nComputador 2: {}'.format(contador1, contador2))
            elif varX == papel and varY == tesoura:
                print('VITÓRIA DO COMPUTADOR 2')
                contador2 += 1
                print('\nComputador 1: {}\nComputador 2: {}'.format(contador1, contador2))
            elif varX == tesoura and varY == papel:
                contador1 += 1
                print('\nComputador 1: {}\nComputador 2: {}'.format(contador1, contador2))
                print('VITÓRIA DO COMPUTADOR 1')

        continuar = int(input('Deseja continuar?\nSIM[1]\nNÃO[2]\n'))
        # continuar se for igual a dois, se for diferente repetir o código
        if continuar == 2:
           print('\nBot 1: {}\nBot 2: {}\nObrigado por jogar!\nEste projeto foi feito por:\nCarlos Aguiar\nEduardo Chechin\nEduardo dos Reis\nGustavo Fagundes'.format(contador1, contador2))
input()