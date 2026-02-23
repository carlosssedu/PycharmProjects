#Elabore um programa que leia um vetor de 10 posições inteiras. Depois, solicite para o usuário um
# número que ele gostaria de pesquisar neste vetor, caso o número exista no vetor, mostre em qual(is)
# posição(ões) ele foi encontrado e quantas ocorrências foram detectadas.
v = [0,0,0,0,0,0,0,0,0,0]
for i in range(len(v)):
    num = int(input(f"{i+1}º número: "))
    v.append(num)

pesquisa = int(input("\nDigite o número que deseja pesquisar: "))

posicoes = []

for i in range(len(v)):
    if v[i] == pesquisa:
        posicoes.append(i)

if posicoes:
    print(f"\nO número {pesquisa} foi encontrado {len(posicoes)} vez(es) nas posições: {posicoes}")
else:
    print(f"\nO número {pesquisa} não foi encontrado no vetor.")

input()
