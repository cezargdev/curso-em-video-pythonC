import colorama
colorama.init()
n1 = int(input('Digite um numero: '))
x2 = n1*2
t = n1*3
rq = n1**(1/2)
print(f'\033[44mO dobro de {n1} é {x2},o triplo é {t} e a raiz quadrada é {rq:.3f}.\033[m  ')
l = input('progama terminado,pressione enter 2 vezes para sair')
exit()
