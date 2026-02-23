contador = 0

while True:
    palavra = input("Digite uma palavra (ou Enter para parar): ")
    if palavra == "":
        break
    contador += palavra.lower().count('a')

print(f"Quantidade de letras 'A': {contador}")
