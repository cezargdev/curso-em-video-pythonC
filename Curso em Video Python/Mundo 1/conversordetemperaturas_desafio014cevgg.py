import colorama
colorama.init()
c = float(input('Digite a temperatura em °C: '))
f = ((9 * c ) / 5) + 32
print(f'A temperatura de \033[32m{c}°C\033[m corresponde a \033[31m{f}°F\033[m.')
l = input('Progama terminado,pressione enter para sair.')
