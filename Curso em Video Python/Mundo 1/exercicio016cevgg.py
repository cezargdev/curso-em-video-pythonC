from colorama import init 
from math import trunc
init()
s1 = float(input('Digite um numero real ou decimal(use "." para digitar,não ","): '))
print(f'A parte inteira de \033[34m{s1}\033[m é \033[36m{trunc(s1)}\033[m.')
o = input('Progama terminado,presssione enter para sair')