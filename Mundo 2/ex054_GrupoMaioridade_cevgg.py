import colorama
colorama.init()
maioridade = 0
menoridade = 0
from datetime import date
for pessoa in range (1,8):
    datanascimento = int(input(f'Em que ano a {pessoa}° nasceu?: '))
    anoatual = date.today().year
    idade = anoatual - datanascimento
    if idade >= 21:
        maioridade = maioridade + 1
    else:
        menoridade = menoridade + 1
print(f'\033[33m{maioridade} pessoas ja atingiram a maioridade (acima de 21 anos) \n'
      f'E {menoridade} pessoas ainda não atingiram a maioridade.\033[m')
o = input('Pressione enter para sair.')