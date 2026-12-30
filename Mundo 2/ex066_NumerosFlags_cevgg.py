cont = s = 0
while True:
    n = int(input('Digite um numero(999 para Parar): '))
    cont += 1
    s += n
    if n == 999:
        break
print(f'{cont} numeros foram digitados e a soma deles é:{s}')
o = input('Pressione enter para sair')