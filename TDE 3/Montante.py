cambio = {"1": 5.00, "2": 6.50, "3": 5.50}  # Cotações de exemplo

opcao = ""
while opcao != "4":
    opcao = input("\nEscolha a moeda (1-USD, 2-GBP, 3-EUR, 4-Sair): ")
    if opcao in cambio:
        montante = input("Digite o valor desejado: ")
        montante = float(montante)
        taxa = 0.05 if montante * cambio[opcao] < 1000 else 0.03
        total = montante * cambio[opcao] * (1 + taxa)
        print(f"Total em reais: R$ {total:.2f} (Taxa: {taxa*100:.0f}%)")
    elif opcao != "4":
        print("Opção inválida!")

print("Operação finalizada.")

input()