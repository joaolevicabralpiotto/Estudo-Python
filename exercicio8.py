
frase = input('digite a frase: ').split(" ")
numero_palavras = len(frase)

contagem = {}

for palavra in frase:
    if palavra in contagem:
        contagem[palavra] += 1
    else:
        contagem[palavra] = 1
    
    for palavra, frequencia in contagem.items():
        print(f"'{palavra}': {frequencia}")










