import colorama
colorama.init()
s3 = float(input('Quanto \033[32mREAIS\033[m você tem na carteira? R$ '))
dol = s3 / 5.67
print(f'com \033[32m{s3:.2f}\033[m reais,você consegue comprar \033[33m{dol:.2f}\033[m Dolares')
l = input('\033[7mprogama terminado. aperte enter para sair\033[m')