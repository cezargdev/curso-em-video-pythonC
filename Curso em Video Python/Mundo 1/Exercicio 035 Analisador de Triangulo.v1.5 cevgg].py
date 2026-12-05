# As variaveis r1,r2 e r3 significam segmento de reta 1,2 e 3.
from colorama import init
init()
print('\033[7m====================ANALISADOR DE TRIÂNGULOS====================\033[m')
r1 = float(input('Digite o primeiro segmento: '))
r2 = float(input('Segundo segmento: '))
r3 = float(input('Terceiro segmento: '))
if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r1 + r2:
    print('\033[32mParabens,Os valores digitados podem formar um triangulo!\033[m')
else:
    print('\033[31mInfelizmente,não é possivel formar um triangulo.\033[m')
o = input('Progama terminado,pressione enter para sair.')