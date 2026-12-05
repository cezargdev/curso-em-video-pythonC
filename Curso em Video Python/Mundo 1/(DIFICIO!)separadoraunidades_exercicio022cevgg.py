import colorama
colorama.init()
# as letras u,d,c,um,umd,umc e umm siginificam respectivamente: u = unidade,d = dezena c = centena,um = unidade de milhar,
# umd = Unidade de Milhar Dezena,umc = Unidade de Milhar Centena e mm = Unidade Milhares.
num = int(input('Digite um numero entre 0 e 9.999.999: '))
u = num // 1 % 10
d = num // 10 % 10
c =  num // 100 % 10
um = num // 1000 % 10
umd = num // 10000 % 10
umc = num // 100000 % 10
umm = num // 1000000 % 10
print(f'\033[33mUnidade de Milhares(1 Milhão):{umm} \n'
    f'Unidade de Milhar Centena:{umc} \n'
    f'unidade de Milhar Dezena:{umd} \n'
    f'Unidade de Milhar:{um} \n'
      f'Centena:{c} \n'
      f'Dezena:{d} \n'
      f'Unidade:{u}\033[m')
o = input('Progama terminado,pressione enter para sair')
 
