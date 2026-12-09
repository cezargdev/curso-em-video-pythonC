# pm significa prestação mensal.
import colorama
colorama.init()
casa = float(input('Qual o valor da casa?: '))
salario = float(input('Qual o seu salario?: '))
anos = float(input('Em quantos anos você quer comprar a casa?: ')) 
pm = casa / (12 * anos)
limite = salario * 30 / 100
if pm > limite:
    print('\033[31mInfelizmente não vai dar. \n'
    'SEU PEDIDO FOI NEGADO.\033[m')
else:
    print(f'\033[32mSua prestação mensal sera de {pm:.2f} \n'
    f'EMPRESTIMO CONCEDIDO.')
o = input('Progama terminado,pressione enter para sair.')