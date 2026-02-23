#Leia três números do teclado e verificar se o primeiro é maior que a soma dos outros dois
v = [0,0,0]
for i in range (len(v)):
    v [i] = int(input(f'Qual número você quer escolher:'))
    print(v)
if v[0] > v[1] + v[2]:
    print (f'O primeiro número é maior que a soma dos outros dois')
else:
    print (f'O primeiro número não é maior que a soma dos outros dois')
input()