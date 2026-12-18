import colorama
colorama.init()
total_divisores = 0
num = int(input('Digite um Numero: '))
for n in range (1, num + 1):
    if num % n == 0:
        total_divisores = total_divisores + 1
if total_divisores == 2:
    print('\033[32mO Numero Digitado é primo!\033[m')
else:
    print('\033[31mO Numero digitado NÃO  é primo!\033[m')
o = input('Pressione enter para sair.')