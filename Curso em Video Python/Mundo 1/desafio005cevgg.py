from colorama import init
init()
n1 = int(input('Digite um numero: '))
s = n1+1
sbtc = n1-1
print(f'\033[3mO Sucessor de {n1} é {s} e o antecessor é {sbtc}\033[m')
l = input('\033[7mprogama terminado,pressione enter 2 vezes para sair.\033[m')
exit()