#m1 significa o numero que vai multiplicar por 1,2,e assim por diante,e t1...Significa tabuada do 1,2,3 e assim vai.
import colorama
colorama.init()
m1 = int(input('Digite um numero para ver a tabuada dele: '))
t1 = m1*1
t2 = m1*2
t3 = m1*3
t4 = m1*4
t5 = m1*5
t6 = m1*6
t7 = m1*7
t8 = m1*8
t9 = m1*9
t10 = m1*10
print(f'A tabuada de \033[7m{m1}\033[m é: \n'
      f'\033[7m{m1} X 1 = {t1} \033[m\n'
      f'\033[7m{m1} X 2 = {t2} \033[m \n'
      f'\033[7m{m1} X 3 = {t3} \033[m \n'
      f'\033[7m{m1} X 4 = {t4} \033[m \n'
      f'\033[7m{m1} X 5 = {t5} \033[m \n'
      f'\033[7m{m1} X 6 = {t6} \033[m \n'
      f'\033[7m{m1} X 7 = {t7} \033[m \n'
      f'\033[7m{m1} X 8 = {t8} \033[m \n'
      f'\033[7m{m1} X 9 = {t9} \033[m \n'
      f'\033[7m{m1} X 10 = {t10}\033[m')
l = input('progama finalizado. pressione enter para sair.')
