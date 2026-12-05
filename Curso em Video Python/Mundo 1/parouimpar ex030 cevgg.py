from colorama import init
init()
numero = int(input('Me diga um numero qualquer: '))
conta = numero % 2
if conta == 0:
    print(f'O Numero {numero} é \033[32mPar\033[m.')
else:
    print(f'O numero {numero} é \033[31mImpar\033[m.')
o = input('Progama terminado,pressione enter paara sair.')
