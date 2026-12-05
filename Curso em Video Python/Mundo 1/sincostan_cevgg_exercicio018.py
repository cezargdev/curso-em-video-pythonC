import math
angulo = float(input('Digite o angulo desejado: '))
sin = math.sin(math.radians(angulo))
cos = math.cos(math.radians(angulo))
tan = math.tan(math.radians(angulo))
print(f'\033[34mO Seno de {angulo} é {sin:.2f}\033[m \n'
      f'\033[35mO Cosseno é \033[35m{cos:.2f} \033[m \n'
      f'\033[36mE o tangente é \033[36m{tan:.2f}\033[m.')
o = input('Progama terminado,pressione enter para sair')
