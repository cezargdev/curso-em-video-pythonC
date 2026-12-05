import colorama
colorama.init()
lar = float(input('Digite o tamanho da largura em metros: '))
alt = float(input('Digite o tamanho da altura em metros: '))
area = lar * alt
ldt = area / 2
print(f'A area do seu comodo é \033[32m{area:.3f} m²\033[m,a dimensão é \033[7m{lar}x{alt}\033[m \n'
      f'e vai ser preciso \033[33m{ldt:.2f}\033[m Litros de Tinta.')
l = input('Progama terminado,pressione enter para sair')
