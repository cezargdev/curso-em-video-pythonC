from colorama import init
init()
n1 = float(input('Digite o valor do salário do funcionário(Sem ponto na unidade de milhar,ex:3667.54): R$ '))
porcentagem = float(input('Digite o valor do aumento(%): '))
calculo = n1 * porcentagem
valoraumento = calculo / 100
valorfinal = n1 + valoraumento
print(f'O valor reajustado do salário do funcionário \n'
      f'é de \033[33mR${valorfinal:.2f}\033[33m.')
l = input('Progama terminado,pressione enter para sair')


