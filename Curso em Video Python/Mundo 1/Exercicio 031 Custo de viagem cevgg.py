import colorama
colorama.init()
valor = float(input('Qual é a distância da sua viagem?(KM): '))
if valor > 200:
    calculo1 = valor * 0.45
    print(f'Com uma distância de \033[32m{valor}\033[m \n'
          f'Você tera que pagar \033[33mR${calculo1:.2f}\033[m.')
else:
    calculo2 = valor * 0.50
    print(f'Com uma distância de \033[32m{valor}\033[m \n'
          f'Você tera que pagar que pagar \033[33mR${calculo2:.2f}\033[m.')
o = input('Progama terminado,pressione enter para sair.')
