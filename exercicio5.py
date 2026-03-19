lista_de_numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
lista_com_quatro_nomes = ['joao', 'ana', 'julio', 'claudia']
lista_dos_anos = [2004, 2026]
soma = 0

#for numero in lista_de_numeros:
#   print(numero)
#   print()

#   for numero in lista_de_numeros:
#     if numero % 2 != 0:
#           soma = soma + numero
#  print(soma)

#for i in range(len(lista_de_numeros)):
#    print(lista_de_numeros[9-i])

#numero_escolhido = int(input('digite o numero para mostrar a tabuada: '))

#for numero in lista_de_numeros:
#    print(f'\n{numero_escolhido} * {numero} = {numero_escolhido * numero} ')

try:
        for i in range(len(lista_de_numeros)):
            soma = soma + lista_de_numeros[i]
            media = soma/len(lista_de_numeros)
        print(f'a media foi de {media}')   
except Exception as e:
    print('aconteceu um erro!')

