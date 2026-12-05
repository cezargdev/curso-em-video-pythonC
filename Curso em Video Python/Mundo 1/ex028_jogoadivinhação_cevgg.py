import random
print('\033[33mVou pensar em um numero entre 0 e 5. Tente adivinhar!\033[m')
num = 0,1,2,3,4,5
numeroescolhido = random.choice(num)
adv = int(input('Em que numero eu pensei?'))
if adv == numeroescolhido:
    print(f'\033[32mParabens! Você acertou! era {numeroescolhido}! \n'
          'VOCÊ GANHOU!\033[m')
else:
    print('\033[31mVocê ERROU!PERDEU!!\033[m')


o = input('Progama terminado,pressione enter para sair')
