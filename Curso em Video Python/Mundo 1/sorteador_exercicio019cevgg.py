import random
aluno1 = input('Digite o nome do primeiro aluno: ')
aluno2 = input('Digite o nome do segundo aluno: ')
aluno3 = input('Digite o nome do terceiro aluno: ')
aluno4 = input('Digite o nome do quarto aluno: ')
lista = [aluno1,aluno2,aluno3,aluno4]
alunoescolhido = random.choice(lista)
print(f'O Aluno escolhido é \033[33m{alunoescolhido}\033[m.')
o = input('\033[7mProgama terminado,pressione enter para sair\033[m')

