estoque = {'pao': 10, 'hamburguer': 12, 'tomate': 5, 'bacon': 5, 'ovo': 5}

cardapio = {
    'x-burguer': ['pao', 'hamburguer'],
    'x-salada': ['pao', 'hamburguer', 'tomate'],
    'x-bacon': ['pao', 'hamburguer', 'tomate', 'bacon'],
    'x-egg': ['pao', 'hamburguer', 'ovo'],
    'x-tudo': ['pao', 'hamburguer', 'tomate', 'hamburguer', 'bacon', 'ovo']
}

while True:
    print("\nCARDÁPIO: ")
    for lanche in cardapio:
        print(lanche)


    pedido = input("\nO que deseja pedir (0 para sair): ").lower()

    if pedido == "0":
        print("Saindo do programa...")
        break

    if pedido not in cardapio:
        print("Item não localizado no cardápio")
        continue

    ingredientes = cardapio[pedido]
    falta = [ing for ing in ingredientes if estoque.get(ing, 0) <= 0]

    if falta:
        for ing in falta:
            print(f"Infelizmente acabou o(a) {ing}")
    else:
        for ing in ingredientes:
            estoque[ing] -= 1
        print(f"Um {pedido} saindo no capricho!")

    print("\nEstoque atualizado:", estoque)
