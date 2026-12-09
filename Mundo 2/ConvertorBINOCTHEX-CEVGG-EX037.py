import colorama
colorama.init()
n1 = int(input('Digite um numero para ver a base de conversão dele: '))
n2 = int(input('Escolha a base que você quer converter \n'
'1 para Binario \n'
'2 para octal \n'
'3 para hexadecimal: '))
if n2 == 1:
    print('\033[34mBINÁRIO:\033[m',bin(n1)[2:])
elif n2 == 2:
    oct(n1)
    print('\033[36mOCTAGONAL:\033[m',oct(n1)[2:])
elif n2 == 3:
   print('\033[35mHEXAGONAL:\033[m',hex(n1)[2:])
else:
    print('\033[31mOPÇÃO INVALIDA.\033[m')
o = input('Pressione enter para sair.')