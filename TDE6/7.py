cidades = ["Curitiba", "Florianópolis", "Porto Alegre", "São Paulo", "Rio de Janeiro"]

distancias = [
    [0,   310, 716, 408, 852],
    [310, 0,   470, 705, 1144],
    [716, 470, 0,   1119, 1553],
    [408, 705, 1119, 0,   429],
    [852, 1144, 1553, 429, 0]
]

print("Cidades disponíveis:")
for i, cidade in enumerate(cidades):
    print(f"{i} - {cidade}")

rota = []
while True:
    entrada = input("Digite o número da próxima cidade (ou 'fim' para terminar): ")
    if entrada.lower() == 'fim':
        break
    cidade = int(entrada)
    if 0 <= cidade < len(cidades):
        rota.append(cidade)
    else:
        print("Código inválido!")

print("\nRoteiro:")
dist_total = 0
for i in range(len(rota) - 1):
    origem = rota[i]
    destino = rota[i + 1]
    dist = distancias[origem][destino]
    print(f"{cidades[origem]} -> {cidades[destino]}: {dist} km")
    dist_total += dist

print("\nCidades no roteiro:", ' -> '.join([cidades[i] for i in rota]))
print("Distância total do roteiro:", dist_total, "km")
input()
