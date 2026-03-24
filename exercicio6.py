lista_de_numeros = []
soma = 0


try:
    for i in range(len(lista_de_numeros)):
        soma = soma + lista_de_numeros[i]
    media = soma/len(lista_de_numeros)
    print(media)
except ZeroDivisionError:
    print("a lista esta vazia!")   


