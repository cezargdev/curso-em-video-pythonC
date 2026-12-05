import colorama
colorama.init()
salario = float(input('Qual é o salario do funcionario?)(Escreva desse jeito/exemplo: 3323.60): '))
if salario > 1250.00:
    calculo1 = salario * 10
    divisão1 = calculo1 / 100
    resultado1 = salario + divisão1
    print(f'com \033[32mR${salario:.2f} de salario,você ganha um aumento de \033[33m10%\033[m \n'
          f'que fica \033[32mR${resultado1:.2f}\033[m')
else:
    calculo2 = salario * 15
    divisão2 = calculo2 / 100
    resultado2 = salario + divisão2
    print(f'com \033[32mR${salario:.2f} de salario,você ganha um aumento de \033[33m15%\033[m \n'
          f'que fica \033[32mR${resultado2:.2f}\033[m')
o = input('Progama terminado,pressione enter para sair')