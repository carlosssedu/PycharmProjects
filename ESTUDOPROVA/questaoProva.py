def cidades_distancias(nome_cidade, distancia_limite):
    cidades = ["Curitiba", "Florianópolis", "Porto Alegre", "Sao Paulo", "Rio de Janeiro"]
    distancias = [
        [0, 310, 716, 408, 852],
        [310, 0, 470, 705, 1144],
        [716, 470, 0, 1115, 1531],
        [408, 705, 1115, 0, 429],
        [852, 1144, 1531, 429, 0]
    ]

    resultado = []
    i = -1
    for pos in range(len(cidades)):
        if cidades[pos] == nome_cidade:
            i = pos

    if i == -1:
        return ["Cidade não encontrada"]

    for j in range(len(cidades)):
        if distancias[i][j] <= distancia_limite and i != j:
            resultado.append(cidades[j])

    return resultado

print(cidades_distancias('Florianópolis',500))
