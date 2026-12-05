import colorama
colorama.init()
frase = str(input('Digite uma frase: ')).strip().lower()
b = frase.count('a')
c = frase.find('a') + 1
d = frase.rfind('a') + 1
print(f'\033[34;43mA sua frase tem {b} "A" ao todo,o primeiro "A" esta na posição {c},e o ultimo na {d}.\033[m')
o = input('Progama Terminado,pressione enter para sair')