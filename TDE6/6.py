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

origem = int(input("Digite o número da cidade de origem: "))
destino = int(input("Digite o número da cidade de destino: "))

print(f"Distância entre {cidades[origem]} e {cidades[destino]}: {distancias[origem][destino]} km")
input()