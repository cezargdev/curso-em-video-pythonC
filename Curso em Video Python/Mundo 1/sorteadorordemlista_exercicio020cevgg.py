import random
aluno1 = input('Digite o nome do primeiro aluno: ')
aluno2 = input('Segundo: ')
aluno3 = input('Terceiro: ')
aluno4 = input('Quarto: ')
'''pescolhido,sescolhido... significa primeiro escolhido,segundo escolhido
e assim por diante
1 = p
2 = s
3 = t
4 = q '''
lista = [aluno1,aluno2,aluno3,aluno4]
random.shuffle(lista)
print(f'\033[32mA ordem de apresentação escolhido é:\033[m')
print(f'\033[33m{lista}\033[m')
o = input('\033[7mProgama terminado,pressione enter para sair\033[m')