palavra = str(input("Digite a palavra: \n"))
palavra = palavra.replace(" ", "")
tamanho = len(palavra)
met_tamanho = len(palavra)//2

for i in range(met_tamanho+1):
    if palavra[i] != palavra[tamanho-i-1]:
        print("não é palindromo")
        break
    elif i == met_tamanho:
        print("é palindromo")
        break