n1 = 0
cont = 0
soma = 0
while n1 != 999:
    n1 = int(input('Digite um numero: '))
    if n1 != 999:
        cont = cont + 1
        soma = soma + n1
    if n1 == 999:
        print(f'Você Digitou {cont} Numeros Antes de 999 e A Soma deles é {soma}')
o = input('Pressione Enter para sair.')