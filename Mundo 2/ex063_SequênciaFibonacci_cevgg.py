s1 = 0
s2 = 1
cont = 3
num = int(input('Digite um numero: '))
n = int(input('Quantos Elementos?: '))
print('----------SEQUÊNCIA DE FIBONACCI----------')
print(s1, s2 ,end= ' ')
while cont <= n:
    prox = s1 + s2
    print(prox,end= ' ')
    s1 = s2
    s2 = prox
    cont = cont + 1
o = input('\n'
          'Pressione enter para sair')
exit()