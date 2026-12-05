import colorama
colorama.init()
from math import sqrt
catetoposto = float(input('(Triangulo Retangulo) \n'
                          'Diga o comprimento do cateto oposto: '))
catetoadjascente = float(input('Digite o comprimento do cateto adjascente: '))
valorhipotenusa = sqrt(catetoposto ** 2 + catetoadjascente ** 2)
print(f'Com \033[35m{catetoposto}\033[m e \033[35m{catetoadjascente}\033[m \n'
      f'O comprimento da hipotonenusa vai ser \033[33m{valorhipotenusa:.2f}\033[m')
l = input('Progama terminado,aperte enter para sair.')