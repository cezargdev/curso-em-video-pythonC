num = int(input('Digite um numero para calcular seu fatorial: '))
fac1 = 1
cal1 = num
while cal1 > 1:
    fac1 = fac1 * cal1
    cal1 = cal1 - 1
    print(f'O Resultado do Fatorial de {num}! é {fac1}')
o = input('Pressione enter para sair. ')