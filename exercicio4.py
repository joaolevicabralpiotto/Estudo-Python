
x = int(input('digite a cordenada X do plano cartesiano: '))
y = int(input('\ndigite a cordenada y do seu plano cartesiano: '))


if x > 0 and y > 0:
    print('Primeiro quadrante')
elif x < 0 and y > 0:
    print('segundo quadrante')
elif x > 0 and y < 0:
    print('quarto quadrante')
elif x < 0 and y < 0:
    print('terceiro quadrante')
else:
    print('os pontos estao na localizacao (0;0)')
