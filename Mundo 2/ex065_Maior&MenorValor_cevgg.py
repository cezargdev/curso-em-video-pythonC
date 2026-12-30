maior = 0
menor = 0
cont = 0
acul = 0
r = 'S'
while r == 'S':
    num = int(input('Digite um numero: '))
    cont = cont +  1
    acul = acul + num
    if cont == 1:
       maior = menor = num 
    if num > maior:
        maior = num
    if num < menor:
        menor = num
    r = str(input('Quer continuar?[S/N]: ')).upper()
if r == 'N':
    media = acul / cont
    print(f'Você Digitou {cont} Numeros,A Média deles é {media:.3f} \n'
          f'O Maior valor digitado foi {maior} e o Menor foi {menor}')
o = input('Pressione enter para sair')