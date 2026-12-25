# invencheck = Check De Inventario
import colorama
cont = 0
print('--------------------')
print('|---DARK MANSION---|')
print('--------------------')
print('Pre-alpha 0.1.22')
inventario = ''
r = 'S'
vida_jogador = 100
arma_equipada = ''
ataque = 5
ataque_vassoura = 10
usos_vassoura = 50
xp = 0
inimigo1 = 'Servo Empoeirado'
vida_inimigo = 25
xp_inimigo = 5
ataque_inimigo = 3
sanduiche_gelado = 8
agua_mineral = 4
while r == 'S':
    menu1 = int(input('Menu: \n'
                      '[1]-Jogar- \n'
                      '[2]-Linguagem- \n'
                      '[3]-Sair- \n'))
    if menu1 == 1:
        print('-----------------------------------')
        acao1 = int(input('Você Acordou em um quarto escuro,Você Consegue ver um \n'
                          'Interruptor Do seu lado,O que você faz? \n'
                          '[1] Para ligar o Interruptor \n'
                          '[2] Para voltar a Durmir \n'))
        if acao1 == 1:
            print('-----------------------------------')
            print('A Luz Foi Ligada,Você estava numa cama,que parece velha \n'
                                  'O Local ao seu redor parece velho tambem,todo feito de madeira \n'
                                  'E piso liso,Você encontra 4 Itens ao seu redor \n'
                                  'Um Cabo de vassoura velho,Agua mineral,Um sanduiche gelado \n'
                                  'E uma Pistola Vazia.')
            while True:
                acao2 = int(input('O que você faz? \n'
                                  '[1] Para pegar O Cabo de vassoura \n'
                                  '[2] Para pegar a Agua Mineral \n'
                                  '[3] Para pegar O Sanduiche Gelado \n'
                                  '[4] Para pegar a Pistola Vazia \n'
                                  '[5] Para Pegar Tudo \n'
                                  '[6] Para Parar De Pegar \n'))
                if acao2 == 1:
                    if 'Cabo De Vassoura ' in inventario:
                        print('\033[33mJá Pegou Esse Item!\033[m')
                    else:
                        cont = cont + 1
                        inventario = inventario + 'Cabo De Vassoura '
                        print('\033[32mItem Pegado\033[m')
                elif acao2 == 2:
                    if 'Agua Mineral ' in inventario:
                        print('\033[33mJá Pegou Esse Item!\033[m')
                    else:
                        cont = cont + 1
                        inventario = inventario + 'Agua Mineral '
                        print('\033[32mItem Pegado\033[m')
                elif acao2 == 3:
                    if 'Sanduiche Gelado ' in inventario:
                        print('\033[33mJá Pegou Esse Item!\033[m')
                    else:
                        cont = cont + 1
                        inventario = inventario + 'Sanduiche Gelado '
                        print('\033[32mItem Pegado\033[m')
                elif acao2 == 4:
                    if 'Pistola Vazia ' in inventario:
                        print('\033[33mJá Pegou Esse Item!\033[m')
                    else:
                        cont = cont + 1
                        inventario = inventario + 'Pistola Vazia '
                        print('\033[32mItem Pegado\033[m')
                elif acao2 == 5:
                    if 'Cabo De Vassoura ' in inventario and 'Agua Mineral ' in inventario and 'Sanduiche Gelado ' in inventario and 'Pistola Vazia ' in inventario:
                        print('\033[33mJá Pegou Esses Itens!\033[m')
                        break
                    else:
                        cont = cont + 4
                        inventario = inventario + 'Cabo De Vassoura ' + 'Agua Mineral ' + 'Sanduiche Gelado ' + 'Pistola Vazia '
                        print('\033[32mItens Pegados\033[m')
                        break
                elif acao2 == 6:
                    break
            print('-----------------------------------')
            acao3 = int(input('Você Saiu Do Quarto,Tinha um Corredor escuro,Tem 2 Portas ao seu lado \n'
                              'O que você vai fazer? \n'
                              '[1] Para A Porta Da Esquerda \n'
                              '[2] Para a Da Direita \n'
                              '[9] Para Inventario \n'))
            if acao3 == 9:
                
                if cont >= 1:
                    while True:
                        print('-----------------------------------')
                        invencheck = int(input(f'Você tem {cont} itens. \n'
                                               f'{inventario} \n'
                                               f'Selecione um destes itens: \n'
                                               f'[1] Para Cabo de Vassoura \n'
                                               f'[2] Para Agua Mineral \n'
                                               f'[3] Para Sanduiche Gelado \n'
                                               f'[4] Para Pistola Vazia \n'
                                               f'[5] Para Sair do Inventario \n'))
                        if 'Cabo De Vassoura ' not in inventario:
                            print('\033[31messe item não existe.\033[m')
                        if 'Agua Mineral ' not in inventario:
                            print('\033[31messe item não existe.\033[m')
                        if 'Sanduiche Gelado ' not in inventario:
                            print('\033[31messe item não existe.\033[m')
                        if 'Pistola Vazia ' not in inventario:
                            print('\033[31messe item não existe.\033[m')
                        elif invencheck == 1:
                            if arma_equipada ==  '':
                                check1 = int(input('O que você quer fazer com o Cabo de Vassoura? \n'
                                                   '[1] Para Equipar \n'
                                                   '[2] Para Inspecionar \n'))
                                if check1 == 1:
                                    arma_equipada = 'Cabo De Vassoura '
                                    print('\033[32mArma Equipada.\033[m')
                                elif check1 == 2:
                                    print(f'\033[33mStatus:{usos_vassoura} usos restantes \n'
                                          '\n'
                                          'Um Cabo de Vassoura velho,mas ainda bom,pode ser usado \n'
                                          'Como Arma.\033[m')
                            elif arma_equipada == 'Cabo De Vassoura ':
                                check1 = int(input('O que você quer fazer com o Cabo de Vassoura? \n'
                                                   '[1] Para Desequipar \n'
                                                   '[2] Para Inspecionar \n'))
                                if check1 == 1:
                                    arma_equipada = ''
                                    print('\033[31mArma Desequipada.\033[m')
                                elif check1 == 2:
                                     print(f'\033[33mStatus:{usos_vassoura} usos restantes \n'
                                           '\n'
                                           'Um Cabo de Vassoura velho,mas ainda bom,pode ser usado \n'
                                           'Como Arma.\033[m')
                        elif invencheck == 2:
                            check2 = int(input('O que você quer fazer com a Agua Mineral? \n'
                                               '[1] Para Usar \n'
                                               '[2] Para Inspecionar \n'))
                            if check2 == 1:
                                if vida_jogador == 100:
                                        print('\033[33mSua Vida Já Esta Cheia\033[m')
                                else:
                                    vida_jogador = vida_jogador + agua_mineral
                                    cont = cont - 1
                                    inventario = inventario.replace('Agua Mineral ', '')
                                    print(f'\033[31mRecuperado {agua_mineral} de vida.\033[m')
                            elif check2 == 2:
                                print('\033[33mUma Garrafa de Agua pequena PET,Recupera 4 de vida.\033[m')