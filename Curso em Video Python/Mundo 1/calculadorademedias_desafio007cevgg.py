print('====================BEM VINDO A CALCULADORAS DE MEDIAS====================')
n1 = float(input('Digite a nota de PORTUGUÊS do aluno: '))
n2 = float(input('Digite a nota de MATEMATICA do aluno: '))
n3 = float(input('Digite a nota de GEOGRAFIA do aluno: '))
n4 = float(input('Digite a nota de HISTORIA do aluno: '))
n5 = float(input('Digite a nota de CIENCIAS do aluno: '))
n6 = float(input('Digite a nota de ARTES do aluno: '))
n7 = float(input('Digite a nota de INGLÊS do aluno: '))
n8 = float(input('Digite a nota de EDUCAÇÃO FISICA do aluno: '))
st = n1+n2+n3+n4+n5+n6+n7+n8
m = st/2
print('\033[3mEste progama pega todas as notas de todas as materias do aluno \n'
      'soma e divide por 2,o limite é o 24 bem padrão das escolas,porem \n'
      'ele não fala se aluno passou ou não,talvez depois eu atualize ele \n'
      'e ele funcione aprovando o aluno,a partir de 16 o aluno passou,mais \n'
      'pode ser alterado depois pedindo ao CEZAR GABRIEL para que mude o \n'
      'ponto em que o aluno passa,este progama tambem não define nada \n'
      'ele serve so como uma calculadora de medias.\033[m') 
print(f'A media do aluno estimada é \033[32m{m}\033[m.')
l = input('progama terminado,pressione enter para sair.')
exit()
