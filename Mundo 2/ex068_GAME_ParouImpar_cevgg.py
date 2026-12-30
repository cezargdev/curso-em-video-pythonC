from colorama import init
from random import randint
print('-'*20)
print('Vamos Jogar Par ou Impar!')
print('-'*20)
cont = 0
while True:
    print('=-'*20)
    jogada = int(input('Escolha um numero: '))
    parimpar = str(input('Quer Par ou Impar?[P/I]: ')).upper().strip()
    jogada_computador = randint(1, 11)
    soma = jogada + jogada_computador
    if parimpar == 'P':
        parimpar_computador = 'I'
    elif parimpar == 'I':
        parimpar_computador = 'P'
    if soma % 2 == 0:
        print('-'*20)
        print(f'Você jogou {jogada} e o computador {jogada_computador},Total de {soma} e deu PAR')
        if parimpar == 'P' and parimpar_computador == 'I':
            cont += 1
            print('-'*20)
            print('\033[32mVOCÊ VENCEU!\033[m \n'
                  '\033[32mVamos Jogar novamente...\033[m')
        if parimpar == 'I' and parimpar_computador == 'P':
            print('-'*20)
            print('\033[31mVOCÊ PERDEU!\033[m \n'
                  f'\033[31mVocê venceu {cont} vezes\033[m')
            break
    elif soma % 2 != 0:
         print('-'*20)
         print(f'Você jogou {jogada} e o computador {jogada_computador},Total de {soma} e deu IMPAR')
         if parimpar == 'I' and parimpar_computador == 'P':
            cont += 1
            print('-'*20)
            print('\033[32mVOCÊ VENCEU!\033[m \n'
                  '\033[32mVamos Jogar novamente...\033[m')
         if parimpar == 'P' and parimpar_computador == 'I':
             print('-'*20)
             print('\033[31mVOCÊ PERDEU!\033[m \n'
                   f'\033[31mVocê venceu {cont} vezes\033[m')
             break
i = input()