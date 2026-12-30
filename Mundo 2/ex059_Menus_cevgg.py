from time import sleep
import colorama
colorama.init()
n1 = float(input('Primeiro Valor: '))
n2 = float(input('Segundo Valor: '))
saida = False
while not saida:
    print('=-=-=-=-=-=-=-=-=-=-=-=-==-=')
    menu = int(input('Escolha o que fazer com esses 2 numeros: \n'
                     '[1] para Somar \n'
                     '[2] para Multiplicar \n'
                     '[3] para Maior \n'
                     '[4] para Novos Numeros \n'
                     '[5] Para Sair deste Progama: '))
    if menu == 1:
        soma = n1 + n2
        print(f'A soma de {n1} + {n2} é igual a {soma}')
    elif menu == 2:
        multi = n1 * n2
        print(f'A Multiplicação de {n1} X {n2} é {multi}')
    elif menu == 3:
        if n1 > n2:
            print(f'{n1} é maior que {n2}')
        elif n2 > n1:
            print(f'{n2} é maior que {n1}')
    elif menu == 4:
        print('Digite os Novos numeros:')
        n1 = float(input('Primeiro Valor: '))
        n2 = float(input('Segundo Valor: '))
    elif menu == 5:
        print('Agradeço por utilizar!')
        sleep(1)
        print('Fechando progama...')
        sleep(3)
        exit()
    else:
        print('\033[31mErro,Selecione uma opção valida.\033[m')