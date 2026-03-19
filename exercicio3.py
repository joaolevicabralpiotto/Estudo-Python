

senha = 12345
usuario = 'joao'

usuario_digitado = input('digite seu usuario: ')
senha_digitado = int(input('\ndigite sua senha: '))

if usuario_digitado == usuario:
    print('usuario correspondido')
else: 
    print('usuario errado')

if senha_digitado == senha:
    print('\nsenha correta')
else:
    print('\n a senha esta errada')