# adv = adivinhaçao
import random
import colorama
colorama.init()
palpites = 0
print('Ver 2.0')
print('\033[33mVou pensar em um numero entre 0 e 10. Tente adivinhar!\033[m')
num = 0,1,2,3,4,5,6,7,8,9,10
numeroescolhido = random.choice(num)
adv = int(input('Em que numero eu pensei?: '))
if adv == numeroescolhido:
    print(f'\033[32mParabens! Você acertou! era {numeroescolhido}! \n'
          'VOCÊ GANHOU!\033[m')
else:
    while adv != numeroescolhido:
        palpites = palpites + 1
        print('\033[31mVocê ERROU!PERDEU!!\033[m')
        adv = int(input('Tente novamente,Em que numero eu pensei?: '))
    if adv == numeroescolhido:
        print(f'\033[32mParabens! Você acertou! era {numeroescolhido}! \n'
                    f'E levou {palpites} palpites!VOCÊ GANHOU!\033[m')     
o = input('Progama terminado,pressione enter para sair')