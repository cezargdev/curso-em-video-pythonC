# invencheck = Check De Inventario
import colorama
cont = 0
print('--------------------')
print('|---DARK MANSION---|')
print('--------------------')
print('Pre-alpha 0.1.11 tyy')
inventario = ''
r = 'S'
vida_jogador = 100
arma_equipada = ''
ataque = 5
xp = 0
inimigo1 = 'Servo Empoeirado'
vida_inimigo = 25
xp_inimigo = 5
ataque_inimigo = 3
while r == 'S':
    menu1 = int(input('Menu: \n'
                      '[1]-Jogar- \n'
                      '[2]-Linguagem- \n'
                      '[3]-Sair- \n'))
    if menu1 == 1:
        acao1 = int(input('Você Acordou em um quarto escuro,Você Consegue ver um \n'
                          'Interruptor Do seu lado,O que você faz? \n'
                          '[1] Para ligar o Interruptor \n'
                          '[2] Para voltar a Durmir \n'))
        if acao1 == 1:
            acao2 = int(input('A Luz Foi Ligada,Você estava numa cama,que parece velha \n'
                                  'O Local ao seu redor parece velho tambem,todo feito de madeira \n'
                                  'E piso liso,Você encontra 4 Itens ao seu redor \n'
                                  'Um Cabo de vassoura velho,Agua mineral,Um sanduiche gelado \n'
                                  'E uma Pistola Vazia,O que você faz? \n'
                                  '[1] Para pegar O Cabo de vassoura \n'
                                  '[2] Para pegar a Agua Mineral \n'
                                  '[3] Para pegar O Sanduiche Gelado \n'
                                  '[4] Para pegar a Pistola Vazia \n'
                                  '[5] Para Pegar Tudo \n'
                                  '[6] Para Parar De Pegar \n'))
            while True:
                acao2 = int(input('O que você faz? \n'
                                  '[1] Para pegar O Cabo de vassoura \n'
                                  '[2] Para pegar a Agua Mineral \n'
                                  '[3] Para pegar O Sanduiche Gelado \n'
                                  '[4] Para pegar a Pistola Vazia \n'
                                  '[5] Para Pegar Tudo \n'
                                  '[6] Para Parar De Pegar \n'))
                if acao2 == 1:
                    if 'Cabo de Vassoura' in inventario:
                        print('\033[33mJá Pegou Esse Item!\033[m')
                    cont = cont + 1
                    inventario = inventario + 'Cabo De Vassoura,'
                    print('Item Pegado')
                elif acao2 == 2:
                    if 'Agua Mineral' in inventario:
                        print('\033[33mJá Pegou Esse Item!\033[m')
                    cont = cont + 1
                    inventario = inventario + 'Agua Mineral,'
                    print('Item Pegado')
                elif acao2 == 3:
                    if 'Sanduiche Gelado' in inventario:
                        print('\033[33mJá Pegou Esse Item!\033[m')
                    cont = cont + 1
                    inventario = inventario + 'Sanduiche Gelado,'
                    print('Item Pegado')
                elif acao2 == 4:
                    if 'Pistola Vazia' in inventario:
                        print('\033[33mJá Pegou Esse Item!\033[m')
                    cont = cont + 1
                    inventario = inventario + 'Pistola Vazia'
                    print('Item Pegado')
                elif acao2 == 5:
                    if 'Cabo de Vassoura' and 'Agua Mineral' and 'Sanduiche Gelado' and 'Pistola Vazia' in inventario:
                        print('\033[33mJá Pegou Esses Itens!\033[m')
                    cont = cont + 4
                    inventario = inventario + 'Cabo De Vassoura' + 'Agua Mineral' + 'Sanduiche Gelado' + 'Pistola Vazia'
                    print('Itens Pegados')
                    break
                elif acao2 == 6:
                    break
            acao3 = int(input('Você Saiu Do Quarto,Tinha um Corredor escuro,Tem 2 Portas ao seu lado \n'
                              'O que você vai fazer? \n'
                              '[1] Para A Porta Da Esquerda \n'
                              '[2] Para a Da Direita \n'
                              '[9] Para Inventario \n'))
            if acao3 == 9:
               if cont >= 1:
                   invencheck = int(input(f'Você tem {cont} itens. \n'
                                          f'{inventario}'))
                
