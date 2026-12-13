from datetime import date
import colorama
colorama.init()
anonascimento = int(input('Digite o ano de nascimento do atleta: '))
atual = date.today().year
idade = atual - anonascimento
if idade <= 9:
    print(f'\033[32mO(a) atleta tem {idade} anos \n'
          f'e foi classificado como\033[m \033[33mMIRIM.\033[m')
elif idade <= 14:
    print(f'\033[32mO(a) atleta tem {idade} anos \n'
          f'e foi classificado como\033[m \033[33mINFANTIL.\033[m')
elif idade <= 19:
    print(f'\033[32mO(a) atleta tem {idade} anos \n'
          f'e foi classificado como\033[m \033[33mJÚNIOR.\033[m')
elif idade <= 25:
    print(f'\033[32mO(a) atleta tem {idade} anos \n'
          f'e foi classififcado como\033[m \033[33mSÊNIOR.\033[m')
elif idade == 137:
    print('Você é o Adolf Hitler?')
else:
    print(f'\033[32mO(a) atleta tem {idade} anos \n'
          f'e foi classificado como\033[m \033[33mMASTER\033[m')
o = input('Progama terminado,pressione enter para sair.')  