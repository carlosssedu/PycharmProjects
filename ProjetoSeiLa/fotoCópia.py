antesFoto = 0.25

depoisFoto = 0.20

copias = int(input ('Quantas cópias:') )

anterior = antesFoto * copias

posterior = depoisFoto * copias

if copias < 100:

    print (f'O valor deu {anterior} R$')

else:
    print (f'O valor deu {posterior} R$')

input()

