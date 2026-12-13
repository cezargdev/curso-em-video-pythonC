import time
import random
import colorama
colorama.init()
jogada = int(input('\033[33mSuas Opções:\033[m \n'
      '[0] PEDRA \n'
      '[1] PAPEL \n'
      '[2] TESOURA \n'
      'Qual Sua Jogada?: '))
computador = random.randint(0,2)
print('PEDRA')
time.sleep(0.5)
print('PAPEL')
time.sleep(0.5)
print('TESOURA!')
time.sleep(0.2)
itens = ['Pedra','Papel','Tesoura']
print(f'Computador escolheu {itens[computador]}')
if jogada == computador:
    print(f'Você escolheu {itens[jogada]} \n'
          '\033[33mEMPATE\033[m')
elif (computador == 0 and jogada == 2) or (computador == 1 and jogada == 0) or (computador == 2 and  jogada == 1):
    print(f'Você escolheu {itens[jogada]} \n'
          '\033[31mVOCÊ PERDEU!\033[m')
elif (computador == 0 and jogada == 1) or (computador == 1 and jogada == 2) or (computador == 2 and jogada == 1):
    print(f'Você escolheu {itens[jogada]} \n'
          '\033[32mVOCÊ GANHOU!\033[m')
else:
    print('\033[31mERRO:OPÇÃO INVALIDA\033[m')
o = input('Pressione enter para sair')
 