from datetime import date
from colorama import init 
init()
ano = int(input('Digite o ano que você quer analisar, \n'
                'ou digite 0 se quer analisar o ano atual: '))
if ano == 0:
    ano = date.today().year

if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
    print(f'\033[32mO ano de {ano} é BISSEXTO.\033[m')
else:
    print(f'\033[33mO ano de {ano} não é BISSEXTO.\033[m')
o = input('Progama Terminado,pressione enter para sair')