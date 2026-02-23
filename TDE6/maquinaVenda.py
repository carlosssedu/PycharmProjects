import math #para arredondar
from tkinter.font import names

# PRODUTOS [ID, Nome, Preço, Estoque]
produtos = [
    [1, "Coca-cola", 3.75, 2], # Produto 1: ID, Nome, Preço, Quantidade em estoque.
    [2, "Pepsi", 3.67, 5],     # Produto 2.
    [3, "Monster", 9.96, 1],   # Produto 3.
    [4, "Café", 1.25, 100],    # Produto 4.
    [5, "Redbull", 13.99, 2],  # Produto 5.
]

# ESTOQUE DE DINHEIRO {Valor: Quantidade}
dinheiro = {
    100.00: 5,   # 5 notas de R$100.
    50.00: 10,   # 10 notas de R$50.
    20.00: 15,   # 15 notas de R$20.
    10.00: 20,   # ...
    5.00: 25,
    2.00: 30,
    1.00: 50,
    0.50: 100,
    0.25: 100,
    0.10: 100,
    0.05: 100,
    0.01: 100,
}


# MOSTRAR PRODUTOS
def mostra_produtos(): # Função para exibir a lista de produtos disponíveis.
    print("\n--- Itens ---") # Cabeçalho para a lista de itens.
    for p in produtos: # Itera sobre cada produto na lista 'produtos'.
        print(f"ID: {p[0]} | Produto: {p[1]:<15} | Preço: R${p[2]:.2f} | Disp: {p[3]}") # Mostra ID, nome (alinhado), preço formatado e estoque / <15 alinha as colunas(todos os nomes tem 15 caracteres
    print("-------------") # Rodapé da lista de itens.


# CALCULAR TROCO
def calcula_troco(valor_troco): # Função para calcular o troco a ser dado.
    troco_det = {} # armazenar os detalhes do troco (valor: quantidade).
    troco_restante = round(valor_troco, 2) # Inicializa o valor restante do troco, arredondado para 2 casas decimais.

    denominacoes = sorted(dinheiro.keys(), reverse=True) # Obtém as denominações de dinheiro disponíveis, em ordem decrescente.

    temp_dinheiro = dinheiro.copy() # Cria uma cópia temporária do estoque de dinheiro para simular o troco.

    for d in denominacoes: # Itera sobre cada denominação de dinheiro.
        if troco_restante >= d: # Verifica se o troco restante é maior ou igual à denominação atual.
            qtd_necessaria = math.floor(troco_restante / d) # Calcula a quantidade máxima dessa denominação que seria necessária.
            qtd_a_usar = min(qtd_necessaria, temp_dinheiro[d]) # Define a quantidade real a ser usada, limitada pelo estoque disponível. min garante que a máquina nunca tente usar mais dinheiro do que realmente possui em estoque

            if qtd_a_usar > 0: # Se houver quantidade para usar dessa denominação.
                troco_det[d] = qtd_a_usar # Adiciona a denominação e a quantidade ao dicionário de troco.
                troco_restante = round(troco_restante - (qtd_a_usar * d), 2) # Subtrai o valor do troco já calculado do restante.
                temp_dinheiro[d] -= qtd_a_usar # Remove a quantidade usada do estoque temporário.

    if troco_restante > 0: # Se ainda houver troco restante depois de tentar todas as denominações.
        return False, {} # Retorna False (não foi possível dar o troco exato) e um dicionário vazio.

    return True, troco_det # Retorna True (troco calculado com sucesso) e os detalhes do troco.


# ATUALIZA ESTOQUE DINHEIRO
def atualiza_dinheiro(troco_det, valor_pago_cliente): # Função para atualizar o estoque de dinheiro da máquina.
    # Adiciona o que o cliente pagou (simplificado)
    for d in sorted(dinheiro.keys(), reverse=True): # Itera sobre as denominações de dinheiro em ordem decrescente.
        while valor_pago_cliente >= d and dinheiro[d] < 200: # Enquanto o valor pago for maior ou igual à denominação e o estoque não estiver cheio (200 é um limite arbitrário).
            dinheiro[d] += 1 # Adiciona uma unidade dessa denominação ao estoque.
            valor_pago_cliente = round(valor_pago_cliente - d, 2) # Subtrai o valor da denominação do que foi pago.

    # Remove o que foi dado de troco
    for d, qtd in troco_det.items(): # Itera sobre os detalhes do troco a ser dado (denominação e quantidade).
        dinheiro[d] -= qtd # Remove a quantidade de dinheiro dada como troco do estoque da máquina.


# MODO CLIENTE
def modo_cliente(): # Função que implementa o modo de operação para o cliente.
    while True: # Loop infinito para permitir múltiplas compras.
        mostra_produtos() # Exibe a lista de produtos ao cliente.

        try: # Bloco try-except para tratar possíveis erros de entrada do usuário.
            escolha = input("ID do produto (ou 'admin', 'sair'): ").strip().lower() # Pede ao cliente para escolher um produto, entrar no modo admin ou sair. (strip remove blanks, lower tira case sensitive)

            if escolha == 'sair': # Se o cliente digitar 'sair'.
                print("Até logo!") # Mensagem de despedida.
                break # Sai do loop, encerrando o modo cliente.

            if escolha == 'admin': # Se o cliente digitar 'admin'.
                modo_administrador() # Chama a função para o modo administrador.
                continue # Continua para a próxima iteração do loop, mostrando os produtos novamente.

            produto_id = int(escolha) # Converte a escolha do cliente para um ID de produto (inteiro).

            produto_selecionado = None # Inicializa a variável para o produto selecionado.
            for p in produtos: # Itera sobre a lista de produtos para encontrar o produto pelo ID.
                if p[0] == produto_id: # Se o ID do produto corresponder ao ID escolhido.
                    produto_selecionado = p # Atribui o produto encontrado à variável.
                    break # Sai do loop.

            if not produto_selecionado: # Se o produto não for encontrado.
                print("ID inválido.") # Mensagem de ID inválido.
                continue # Volta para o início do loop.

            nome = produto_selecionado[1] # Obtém o nome do produto selecionado.
            preco = produto_selecionado[2] # Obtém o preço do produto selecionado.
            estoque = produto_selecionado[3] # Obtém a quantidade em estoque do produto selecionado.

            if estoque == 0: # Se o produto estiver fora de estoque.
                print(f"Fora de estoque: {nome}.") # Mensagem de produto fora de estoque.
                continue # Volta para o início do loop.

            print(f"Você pegou: {nome} - Preço: R${preco:.2f}") # Informa o produto e seu preço.

            pago = 0.0 # Inicializa o valor pago pelo cliente.
            while pago < preco: # Loop para receber o pagamento até que seja suficiente.
                try: # Bloco try-except para tratar entrada de pagamento.
                    valor_input = float(input(f"Pague R${preco:.2f} ou mais (Já tem R${pago:.2f}): ")) # Pede o valor do pagamento.
                    pago += valor_input # Adiciona o valor inserido ao total pago.
                    if pago < preco: # Se o valor pago ainda for menor que o preço.
                        print(f"Falta R${preco - pago:.2f}.") # Informa quanto ainda falta.
                except ValueError: # Se o valor inserido não for um número.
                    print("Só números.") # Mensagem de erro.

            troco = round(pago - preco, 2) # Calcula o troco, arredondado para 2 casas decimais.

            if troco > 0: # Se houver troco a ser dado.
                print(f"Calculando troco de R${troco:.2f}...") # Mensagem de cálculo de troco.
                pode_trocar, troco_para_cliente = calcula_troco(troco) # Chama a função para calcular o troco.

                if pode_trocar: # Se a máquina puder dar o troco.
                    print("\n--- Seu Troco ---") # Cabeçalho para os detalhes do troco.
                    for d, qtd in troco_para_cliente.items(): # Itera sobre as denominações e quantidades do troco.
                        if d >= 2.00: # Se a denominação for R$2 ou mais (considerado nota).
                            print(f"{qtd} nota(s) de R${d:.2f}") # Exibe a quantidade de notas.
                        else: # Caso contrário (considerado moeda).
                            print(f"{qtd} moeda(s) de R${d:.2f}") # Exibe a quantidade de moedas.
                    print("-------------------") # Rodapé dos detalhes do troco.

                    produto_selecionado[3] -= 1 # Diminui o estoque do produto comprado.
                    atualiza_dinheiro(troco_para_cliente, pago) # Atualiza o estoque de dinheiro da máquina.
                    print(f"Pegue sua {nome}!") # Mensagem para pegar o produto.
                else: # Se a máquina não tiver troco suficiente.
                    print("Sem troco. Compra cancelada.") # Mensagem de compra cancelada por falta de troco.
                    print("Escolha outro produto ou tente novamente.") # Sugestão ao cliente.
            else: # Se não houver troco (pagamento exato).
                produto_selecionado[3] -= 1 # Diminui o estoque do produto comprado.
                print(f"Pegue sua {nome}!") # Mensagem para pegar o produto.

        except ValueError: # Captura erro se a entrada não for um número válido.
            print("Algo deu errado na entrada.") # Mensagem de erro genérica.
        except Exception as e: # Captura qualquer outro erro inesperado.
            print(f"Erro: {e}") # Exibe a mensagem de erro.


# MODO ADM
def modo_administrador(): # Função para o modo administrador da máquina.
    print("Bem-vindo, Admin.") # Mensagem de boas-vindas ao admin.

    while True: # Loop infinito para o menu do administrador.
        print("\n--- Admin ---") # Cabeçalho do menu admin.
        print("1. Adicionar Produto") # Opção para adicionar novo produto.
        print("2. Editar Produto") # Opção para editar produto existente.
        print("3. Remover Produto") # Opção para remover produto.
        print("4. Ver Dinheiro da Máquina") # Opção para ver o estoque de dinheiro.
        print("5. Adicionar Dinheiro de Troco") # Opção para adicionar dinheiro ao estoque de troco.
        print("6. Sair do Admin") # Opção para sair do modo admin.

        opcao_admin = input("Escolha: ").strip() # Pede ao admin para escolher uma opção.

        if opcao_admin == '1': # Se a opção for '1'.
            adiciona_produto() # Chama a função para adicionar produto.
        elif opcao_admin == '2': # Se a opção for '2'.
            edita_produto() # Chama a função para editar produto.
        elif opcao_admin == '3': # Se a opção for '3'.
            remove_produto() # Chama a função para remover produto.
        elif opcao_admin == '4': # Se a opção for '4'.
            mostra_dinheiro() # Chama a função para mostrar o dinheiro da máquina.
        elif opcao_admin == '5': # Se a opção for '5'.
            adiciona_dinheiro_troco() # Chama a função para adicionar dinheiro de troco.
        elif opcao_admin == '6': # Se a opção for '6'.
            print("Saindo do Admin.") # Mensagem de saída.
            break # Sai do loop, encerrando o modo admin.
        else: # Se a opção for inválida.
            print("Opção inválida.") # Mensagem de opção inválida.


def adiciona_produto(): # Função para adicionar um novo produto.
    print("\n--- Adicionar Novo Produto ---") # Cabeçalho.
    try: # Bloco try-except para tratamento de erros.
        novo_id = max([p[0] for p in produtos]) + 1 if produtos else 1 # Gera um novo ID baseado no maior ID existente ou 1 se a lista estiver vazia.
        nome = input("Nome: ").strip() # Pede o nome do produto.
        preco = float(input("Preço: R$")) # Pede o preço e converte para float.
        estoque = int(input("Estoque: ")) # Pede o estoque e converte para int.

        if preco <= 0 or estoque < 0: # Valida que preço e estoque sejam positivos ou não negativos.
            print("Preço e estoque devem ser positivos.") # Mensagem de erro.
            return # Sai da função.

        produtos.append([novo_id, nome, preco, estoque]) # Adiciona o novo produto à lista.
        print(f"'{nome}' (ID: {novo_id}) adicionado!") # Confirmação de adição.
    except ValueError: # Captura erro se a entrada não for válida.
        print("Entrada inválida.") # Mensagem de erro.


def edita_produto(): # Função para editar um produto existente.
    mostra_produtos() # Mostra os produtos atuais.
    print("\n--- Editar Produto ---") # Cabeçalho.
    try: # Bloco try-except.
        produto_id = int(input("ID do produto a editar: ")) # Pede o ID do produto a ser editado.

        produto_achado = False # Flag para verificar se o produto foi encontrado.
        for p in produtos: # Itera sobre os produtos.
            if p[0] == produto_id: # Se o ID do produto corresponder.
                print(f"Editando: {p[1]}") # Informa qual produto está sendo editado.
                novo_nome = input(f"Novo nome ({p[1]}): ").strip() # Pede o novo nome (mostrando o atual).
                novo_preco = float(input(f"Novo preço ({p[2]:.2f}): R$")) # Pede o novo preço (mostrando o atual).
                novo_estoque = int(input(f"Novo estoque ({p[3]}): ")) # Pede o novo estoque (mostrando o atual).

                if novo_preco <= 0 or novo_estoque < 0: # Valida novo preço e estoque.
                    print("Preço e estoque devem ser positivos.") # Mensagem de erro.
                    return # Sai da função.

                p[1] = novo_nome if novo_nome else p[1] # Atualiza o nome, se um novo nome for fornecido.
                p[2] = novo_preco # Atualiza o preço.
                p[3] = novo_estoque # Atualiza o estoque.
                print(f"'{p[1]}' atualizado!") # Confirmação de atualização.
                produto_achado = True # Define a flag como True.
                break # Sai do loop.

        if not produto_achado: # Se o produto não for encontrado.
            print("Produto não encontrado.") # Mensagem.
    except ValueError: # Captura erro se a entrada não for válida.
        print("Entrada inválida.") # Mensagem de erro.


def remove_produto(): # Função para remover um produto.
    mostra_produtos() # Mostra os produtos atuais.
    print("\n--- Remover Produto ---") # Cabeçalho.
    try: # Bloco try-except.
        produto_id = int(input("ID do produto a remover: ")) # Pede o ID do produto a ser removido.

        produto_removido = False # Flag para verificar se o produto foi removido.
        for i, p in enumerate(produtos): # Itera sobre os produtos com o índice.
            if p[0] == produto_id: # Se o ID do produto corresponder.
                confirmacao = input(f"Tem certeza que deseja remover '{p[1]}'? (s/n): ").strip().lower() # Pede confirmação.
                if confirmacao == 's': # Se confirmado.
                    del produtos[i] # Remove o produto da lista pelo índice.
                    print(f"'{p[1]}' removido!") # Confirmação.
                else: # Se não confirmado.
                    print("Remoção cancelada.") # Mensagem de cancelamento.
                produto_removido = True # Define a flag como True.
                break # Sai do loop.

        if not produto_removido: # Se o produto não for encontrado.
            print("Produto não encontrado.") # Mensagem.
    except ValueError: # Captura erro se a entrada não for válida.
        print("Entrada inválida.") # Mensagem de erro.


def mostra_dinheiro(): # Função para exibir o dinheiro disponível na máquina.
    print("\n--- Dinheiro na Máquina ---") # Cabeçalho.
    for d in sorted(dinheiro.keys(), reverse=True): # Itera sobre as denominações em ordem decrescente.
        print(f"R${d:.2f}: {dinheiro[d]} unid.") # Mostra cada denominação e sua quantidade.
    print("-------------------------") # Rodapé.


def adiciona_dinheiro_troco(): # Função para adicionar dinheiro ao estoque de troco.
    print("\n--- Adicionar Dinheiro de Troco ---") # Cabeçalho.
    mostra_dinheiro() # Mostra o estoque atual de dinheiro.
    try: # Bloco try-except.
        denominacao = float(input("Valor da nota/moeda (ex: 50.00, 0.10): R$")) # Pede o valor da denominação a ser adicionada.
        if denominacao not in dinheiro: # Se a denominação não for válida.
            print("Valor não existe nas denominações aceitas.") # Mensagem de erro.
            return # Sai da função.

        quantidade = int(input(f"Quantas de R${denominacao:.2f} adicionar? ")) # Pede a quantidade a ser adicionada.
        if quantidade <= 0: # Se a quantidade não for positiva.
            print("A quantidade deve ser positiva.") # Mensagem de erro.
            return # Sai da função.

        dinheiro[denominacao] += quantidade # Adiciona a quantidade à denominação no estoque.
        print(f"{quantidade} de R${denominacao:.2f} adicionadas.") # Confirmação.
    except ValueError: # Captura erro se a entrada não for válida.
        print("Entrada inválida.") # Mensagem de erro.


# COMEÇA A MÁQUINA
if modo_cliente() == "_main_": # Verifica se o script está sendo executado diretamente.
    modo_cliente() # Inicia a máquina de vendas no modo cliente.