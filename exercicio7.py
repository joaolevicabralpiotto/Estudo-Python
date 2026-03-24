dicionario_pessoa = {'nome':'joao levi', 'idade': '20', 'sexo':'masculino'}

print(dicionario_pessoa)
print()

dicionario_pessoa['idade'] = '15'

print(dicionario_pessoa)

dicionario_pessoa['profissao'] = 'estagiario TCS'

print(dicionario_pessoa)

del dicionario_pessoa['sexo']

print()
print(dicionario_pessoa)

dicionario_numeros = {numero:numero*numero for numero in range(1,6)}


print(dicionario_numeros)

dicionario_chaves = {'chave1':'conteudo1', 'chave2':'conteudo2', 'chave3':'conteudo3', 'chave4':'conteudo4'}

if 'chave1' in dicionario_chaves:
    print('o dicionario possui a chave 1')
else:
    print('o dicionario nao possui a chave1')


