# invencheck = Check De Inventario,acluta = Ação Luta
from time import sleep
import colorama
cont = 0
print('--------------------')
print('|---DARK MANSION---|')
print('--------------------')
print('Alpha 0.3.12')
inventario = ''
r = 'S'
vida_jogador = 100
sala_balas_visitada = False
batalha_acontecida = False
arma_equipada = ''
ataque = 5
ataque_vassoura = 10
ataque_coronhada = 7
ataque_pistola = 13
balas = 0
usos_vassoura = 50
xp = 0
inimigo1 = 'Servo Empoeirado'
vida_inimigo = 25
xp_inimigo = 5
ataque_inimigo1 = 3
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
                          '[1] Ligar o Interruptor \n'
                          '[2] Voltar a Durmir \n'))
        if acao1 == 1:
            print('-----------------------------------')
            print('A Luz Foi Ligada,Você estava numa cama,que parece velha \n'
                                  'O Local ao seu redor parece velho tambem,todo feito de madeira \n'
                                  'E piso liso,Você encontra 4 Itens ao seu redor \n'
                                  'Um Cabo de vassoura velho,Agua mineral,Um sanduiche gelado \n'
                                  'E uma Pistola.')
            while True:
                acao2 = int(input('O que você faz? \n'
                                  '[1] Pegar O Cabo de vassoura \n'
                                  '[2] Pegar A Agua Mineral \n'
                                  '[3] Pegar O Sanduiche Gelado \n'
                                  '[4] Pegar A Pistola \n'
                                  '[5] Pegar Tudo \n'
                                  '[6] Parar De Pegar \n'))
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
                    if 'Pistola ' in inventario:
                        print('\033[33mJá Pegou Esse Item!\033[m')
                    else:
                        cont = cont + 1
                        inventario = inventario + 'Pistola '
                        print('\033[32mItem Pegado\033[m')
                elif acao2 == 5:
                    if 'Cabo De Vassoura ' in inventario and 'Agua Mineral ' in inventario and 'Sanduiche Gelado ' in inventario and 'Pistola ' in inventario:
                        print('\033[33mJá Pegou Esses Itens!\033[m')
                        break
                    else:
                        cont = cont + 4
                        inventario = inventario + 'Cabo De Vassoura ' + 'Agua Mineral ' + 'Sanduiche Gelado ' + 'Pistola '
                        print('\033[32mItens Pegados\033[m')
                        break
                elif acao2 == 6:
                    break
            while True:
                print('-----------------------------------')
                acao3 = int(input('Você Saiu Do Quarto,Tinha um Corredor escuro,Tem 2 Portas ao seu lado \n'
                                  'O que você vai fazer? \n'
                                  '[1] Ir a Porta Da Esquerda \n'
                                  '[2] Ir a Da Direita \n'
                                  '[3] Seguir em Frente \n'
                                  '[9] Abrir Inventario \n'))
                if acao3 == 9:                    
                    if cont >= 1:
                        inven_aberto = True
                        while inven_aberto == True:
                            print('-----------------------------------')
                            invencheck = int(input(f'Você tem {cont} itens. \n'
                                                   f'{inventario} \n'
                                                   f'Selecione um destes itens: \n'
                                                   f'[1] Cabo de Vassoura \n'
                                                   f'[2] Agua Mineral \n'
                                                   f'[3] Sanduiche Gelado \n'
                                                   f'[4] Pistola \n'
                                                   f'[5] Sair do Inventario \n'))
                            if 'Cabo De Vassoura ' not in inventario:
                                print('\033[31messe item não existe.\033[m')
                            if 'Agua Mineral ' not in inventario:
                                print('\033[31messe item não existe.\033[m')
                            if 'Sanduiche Gelado ' not in inventario:
                                print('\033[31messe item não existe.\033[m')
                            if 'Pistola ' not in inventario:
                                print('\033[31messe item não existe.\033[m')
                            if invencheck == 1:
                                if arma_equipada == 'Pistola ':
                                    confirm = str(input(f'\033[33m Você Ja Esta com {arma_equipada} equipada!Tem certeza que \n'
                                                        'Quer Trocar?[S/N]:\033[m \n')).upper()
                                    if confirm == 'S':
                                        arma_equipada = 'Cabo De Vassoura '
                                        print('\033[32mArma Trocada (Cabo De Vassoura da 10 de Dano).\033[m')
                                elif arma_equipada ==  '':
                                    check1 = int(input('O que você quer fazer com o Cabo de Vassoura? \n'
                                                       '[1] Equipar \n'
                                                       '[2] Inspecionar \n'))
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
                                                       '[1] Desequipar \n'
                                                       '[2] Inspecionar \n'))
                                    if check1 == 1:
                                        arma_equipada = ''
                                        print('\033[31mArma Desequipada.\033[m')
                                    elif check1 == 2:
                                         print(f'\033[33mStatus:{usos_vassoura} usos restantes \n'
                                               '\n'
                                               'Um Cabo de Vassoura velho,mas ainda bom,pode ser usado \n'
                                               'Como Arma,Da 10 de dano.\033[m')
                            elif invencheck == 2:
                                check2 = int(input('O que você quer fazer com a Agua Mineral? \n'
                                                   '[1] Usar \n'
                                                   '[2] Inspecionar \n'))
                                if check2 == 1:
                                    if vida_jogador == 100:
                                            print('\033[33mSua Vida Já Esta Cheia\033[m')
                                    else:
                                        vida_jogador = vida_jogador + agua_mineral
                                        cont = cont - 1
                                        inventario = inventario.replace('Agua Mineral ', '')
                                        print(f'\033[32mRecuperado {agua_mineral} de vida.\033[m')
                                elif check2 == 2:
                                    print('\033[33mUma Garrafa de Agua pequena PET,Recupera 4 de vida.\033[m')
                            elif invencheck == 3:
                                check3 = int(input('O que você quer fazer com Sanduiche Gelado? \n'
                                                   '[1] Usar \n'
                                                   '[2] Inscpecionar \n'))
                                if check3 == 1:
                                    if vida_jogador == 100:
                                        print('\033[33mSua Vida Já Esta Cheia\033[m')
                                    else:
                                        vida_jogador = vida_jogador + sanduiche_gelado
                                        cont = cont - 1
                                        inventario = inventario.replace('Sanduiche Gelado ', '')
                                        print('\033[31mRecuperado {sanduiche_gelado} de vida.\033[m')
                                elif check3 == 2:
                                    print('\033[33mUm Sanduiche de Pão contendo Alface Seco,Carne mal-feita e 1 Bacon. \n'
                                          'Recupera 8 De Vida.\033[m')
                            elif invencheck == 4:
                                check4 = int(input('O que você quer fazer com Pistola? \n'
                                                   '[1] Equipar \n'
                                                   '[2] Inspescionar \n'))
                                if check4 == 1:
                                    if arma_equipada == 'Cabo De Vassoura ':
                                        confirm = str(input(f'\033[33m Você Ja Esta com {arma_equipada} equipada!Tem certeza que \n'
                                                            'Quer Trocar?[S/N]:\033[m \n')).upper()
                                        if confirm == 'S':
                                            arma_equipada = 'Pistola '
                                            print('\033[32mArma Trocada (Pistola da 7 de dano e com balas 13).\033[m')
                                    elif arma_equipada == '':
                                        arma_equipada = 'Pistola '
                                        print('\033[32mArma Equipada\033[m')
                                    elif arma_equipada == 'Pistola ':
                                        check4 = int(input('O que você quer fazer com Pistola? \n'
                                                           '[1] Desequipar \n'
                                                           '[2] Inspescionar \n'))
                                        if check4 == 1:
                                            arma_equipada == ''
                                            print('\033[31mArma Desequipada.\033[m')
                                if check4 == 2:
                                    print(f'\033[33m{balas} Balas Restantes \n'
                                          'Uma pistola de bom calibre,ela da 7 de dano sem balas e 13 com balas.\033[m')
                            elif invencheck == 5:
                                inven_aberto = False
                if acao3 == 1:
                    print('-----------------------------------')
                    while True:
                        if batalha_acontecida == False:
                            print('-----------------------------------')
                            acluta = int(input(f'{inimigo1} quer te matar! \n'
                                               f'HP:{vida_jogador} \n'
                                               f'HP do Inimigo:{vida_inimigo} \n'
                                               'O Que você faz? \n'
                                               '[1] Atacar \n'
                                               '[2] Checkar \n'
                                               '[3] Inventario \n'))
                            if acluta == 1:
                                if arma_equipada == '':
                                    vida_inimigo = vida_inimigo - ataque
                                    vida_jogador = vida_jogador - ataque_inimigo1
                                    print(f'Deu {ataque} de Dano e recebeu {ataque_inimigo1}!')
                                if arma_equipada == 'Cabo De Vassoura ':
                                    vida_inimigo = vida_inimigo - ataque_vassoura
                                    vida_jogador = vida_jogador - ataque_inimigo1
                                    usos_vassoura = usos_vassoura - 1
                                    print(f'Deu {ataque_vassoura} de Dano e recebeu {ataque_inimigo1}!')
                                if arma_equipada == 'Pistola ':
                                    if balas == 0:
                                        vida_inimigo = vida_inimigo - ataque_coronhada
                                        vida_jogador = vida_jogador - ataque_inimigo1
                                        balas = balas - 1
                                        print(f'Deu {ataque_coronhada} de Dano e recebeu {ataque_inimigo1}!')
                                    else:
                                        vida_inimigo = vida_inimigo - ataque_pistola
                                        vida_jogador = vida_jogador - ataque_inimigo1
                                        print(f'Deu {ataque_pistola} de Dano e recebeu {ataque_inimigo1}!')

                            if acluta == 2:
                                print(f'\033[33m "{inimigo1}" \n'
                                      f'\n'
                                      f'Um servo todo empoeirado e decaido,até tropeçando \n'
                                      f'Ele clama pelo nome de Alguma coisa que você não entende direito... \n'
                                      f'\n'
                                      f'Tem {vida_inimigo} de Vida e {ataque_inimigo1} de Dano\033[m')
                            if acluta == 3:
                                if cont >= 1:
                                  inven_aberto = True
                                  while inven_aberto == True:
                                      print('-----------------------------------')
                                      invencheck = int(input(f'Você tem {cont} itens. \n'
                                                             f'{inventario} \n'
                                                             f'Selecione um destes itens: \n'
                                                             f'[1] Cabo de Vassoura \n'
                                                             f'[2] Agua Mineral \n'
                                                             f'[3] Sanduiche Gelado \n'
                                                             f'[4] Pistola \n'
                                                             f'[5] Sair do Inventario \n'))
                                      if 'Cabo De Vassoura ' not in inventario:
                                        print('\033[31messe item não existe.\033[m')
                                      if 'Agua Mineral ' not in inventario:
                                        print('\033[31messe item não existe.\033[m')
                                      if 'Sanduiche Gelado ' not in inventario:
                                        print('\033[31messe item não existe.\033[m')
                                      if 'Pistola ' not in inventario:
                                        print('\033[31messe item não existe.\033[m')
                                      if invencheck == 1:
                                          if arma_equipada == 'Pistola ':
                                              confirm = str(input(f'\033[33m Você Ja Esta com {arma_equipada} equipada!Tem certeza que \n'
                                                                  'Quer Trocar?[S/N]:\033[m \n')).upper()
                                              if confirm == 'S':
                                                  arma_equipada = 'Cabo De Vassoura '
                                                  print('\033[32mArma Trocada (Cabo De Vassoura da 10 de Dano).\033[m')
                                          if arma_equipada ==  '':
                                              check1 = int(input('O que você quer fazer com o Cabo de Vassoura? \n'
                                                                 '[1] Equipar \n'
                                                                 '[2] Inspecionar \n'))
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
                                                                 '[1] Desequipar \n'
                                                                 '[2] Inspecionar \n'))
                                              if check1 == 1:
                                                  arma_equipada = ''
                                                  print('\033[31mArma Desequipada.\033[m')
                                              elif check1 == 2:
                                                   print(f'\033[33mStatus:{usos_vassoura} usos restantes \n'
                                                         '\n'
                                                         'Um Cabo de Vassoura velho,mas ainda bom,pode ser usado \n'
                                                         'Como Arma,Da 10 de dano.\033[m')
                                      elif invencheck == 2:
                                          check2 = int(input('O que você quer fazer com a Agua Mineral? \n'
                                                             '[1] Usar \n'
                                                             '[2] Inspecionar \n'))
                                          if check2 == 1:
                                              if vida_jogador == 100:
                                                  print('\033[33mSua Vida Já Esta Cheia\033[m')
                                              else:
                                                  vida_jogador = vida_jogador + agua_mineral
                                                  cont = cont - 1
                                                  inventario = inventario.replace('Agua Mineral ', '')
                                                  print(f'\033[32mRecuperado {agua_mineral} de vida.\033[m')
                                          elif check2 == 2:
                                              print('\033[33mUma Garrafa de Agua pequena PET,Recupera 4 de vida.\033[m')
                                      elif invencheck == 3:
                                          check3 = int(input('O que você quer fazer com Sanduiche Gelado? \n'
                                                             '[1] Usar \n'
                                                             '[2] Inscpecionar \n'))
                                          if check3 == 1:
                                              if vida_jogador == 100:
                                                  print('\033[33mSua Vida Já Esta Cheia\033[m')
                                              else:
                                                  vida_jogador = vida_jogador + sanduiche_gelado
                                                  cont = cont - 1
                                                  inventario = inventario.replace('Sanduiche Gelado ', '')
                                                  print('\033[31mRecuperado {sanduiche_gelado} de vida.\033[m')
                                          elif check3 == 2:
                                              print('\033[33mUm Sanduiche de Pão contendo Alface Seco,Carne mal-feita e 1 Bacon. \n'
                                                    'Recupera 8 De Vida.\033[m')
                                      elif invencheck == 4:
                                          check4 = int(input('O que você quer fazer com Pistola Vazia? \n'
                                                             '[1] Equipar \n'
                                                             '[2] Inspescionar \n'))
                                          if check4 == 1:
                                              if arma_equipada == 'Cabo De Vassoura ':
                                                  confirm = str(input(f'\033[33m Você Ja Esta com {arma_equipada} equipada!Tem certeza que \n'
                                                                      'Quer Trocar?[S/N]:\033[m \n')).upper()
                                                  if confirm == 'S':
                                                      arma_equipada = 'Pistola '
                                                      print('\033[32mArma Trocada (Pistola Sem Balas da 7 de dano e com balas 13 de dano).\033[m')
                                              elif arma_equipada == '':
                                                  arma_equipada = 'Pistola '
                                                  print('\033[32mArma Equipada\033[m')
                                              elif arma_equipada == 'Pistola ':
                                                  check4 = int(input('O que você quer fazer com Pistola Vazia? \n'
                                                                     '[1] Desequipar \n'
                                                                     '[2] Inspescionar \n'))
                                                  if check4 == 1:
                                                      arma_equipada == ''
                                                      print('\033[31mArma Desequipada.\033[m')
                                          if check4 == 2:
                                              print(f'\033[33m{balas} balas restantes \n'
                                                    'Uma Pistola de bom Calibre,ela da 7 de dano sem balas e 13 com Balas.\033[m')
                                      elif invencheck == 5:
                                          inven_aberto = False
                            elif vida_jogador <= 0 or vida_inimigo <= 0:
                                if vida_inimigo <= 0:
                                    print('\033[32mVocê Ganhou!\033[m \n'
                                          'O Inimigo foi Derrotado! \n'
                                          f'Recebeu {xp_inimigo} de XP')
                                    xp = xp_inimigo
                                    batalha_acontecida = True
                                    break
                                elif vida_jogador <= 0:
                                    print('\033[31mVOCÊ PERDEU!\033[m')
                                    print('Fechando o Jogo...')
                                    sleep(2.5)
                                    batalha_acontecida = True
                                    exit()
                        elif batalha_acontecida == True:
                            print('\033[33mVocê ja entrou e derrotou o inimigo que estava aqui,Tem mais nada pra fazer aqui.\033[m')
                            break
                if acao3 == 2: 
                    if sala_balas_visitada == False:
                        sala_balas_visitadas = True
                        print('-----------------------------------')
                        print('Você entrou na porta da direita... \n'
                              '\033[32mE Você Achou \033[33m10 Balas!\033[m \n'
                              '\033[32mBalas Foi Adicionada a sua Pistola.\033[m \n'
                              'Agora sua Pistola dara 13 de dano.')
                        
                        if 'Pistola ' in inventario:
                           balas = 10
                           sala_balas_visitadas = True
                        else:
                            
                            print('Mas você não tinha nenhuma pistola')
                    elif sala_balas_visitadas == True:
                            print('\033[33mVocê ja entrou e vasculhou essa sala,não tem mais nada aqui.\033[m')