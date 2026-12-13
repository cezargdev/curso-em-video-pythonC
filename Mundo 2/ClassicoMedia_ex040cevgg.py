import colorama
colorama.init()
n1 = float(input('Digite a primeira nota do aluno: '))
n2 = float(input('Digite a segunda nota do aluno: '))
media = (n1 + n2) / 2
if media < 5.0:
    print(f'\033[31mO aluno teve uma média de {media} \n'
          f'Portanto esta REPROVADO.\033[m')
elif media < 6.9:
    print(f'\033[33mO Aluno teve uma média de {media} \n'
          f'Portanto ele esta de RECUPERAÇÃO.\033[m')
else:
    print(f'\033[32mO Aluno teve uma média de {media} \n'
          f'Portanto o aluno PASSOU.\033[m')
o = input('Progama Terminado,pressione enter para sair.')