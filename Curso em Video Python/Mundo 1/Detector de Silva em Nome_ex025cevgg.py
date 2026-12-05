import colorama
colorama.init()
nome = str(input('Digite Seu Nome: ')).title().strip()
d = nome.split()
e = 'Silva' in nome
print('\033[33mSeu nome tem Silva?:\033[m',e)
o = input('Progama terminado,pressione enter para sair')