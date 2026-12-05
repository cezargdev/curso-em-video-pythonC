# as variaveis p,s e t significam primeiro,segundo e e terceiro, e L Significa lista.
from colorama import init
init()
p = int(input('Digite o primeiro numero: '))
s = int(input('Digite o segundo numero: '))
t = int(input('Digite o terceiro numero: '))
l = [p,s,t]
print(f'O maior numero digitado foi \033[34m{max(l)}\033[m. \n'
      f'E o menor digitado foi \033[31m{min(l)}\033[m.')

o = input('Progama Terminado,pressione enter para sair.')