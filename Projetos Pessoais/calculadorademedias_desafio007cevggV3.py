import colorama()
colorama.init()
print('\033[7m====================BEM VINDO A CALCULADORAS DE MEDIAS====================\033[m')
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
print('Este progama pega todas as notas de todas as materias do aluno \n'
      'soma e divide por 2,o limite é o 24 bem padrão das escolas \n'
      'a partir de 16 o aluno passou,mais \n'
      'pode ser alterado depois pedindo ao Cezar para que mude o \n'
      'ponto em que o aluno passa,este progama tambem não define nada \n'
      'ele serve so como uma calculadora de medias.') 
print(f'A media do aluno estimada é {m}.')
if m >= 16:
    print('\033[32mAluno PASSOU.\033[m \n'
          '\033[32mAPROVADO.\033[m')
else:
    print('\033[31mO Aluno não passou.\033[m \n'
          'REPROVADO.\033[m')
l = input('progama terminado,pressione enter para sair.')
exit()

