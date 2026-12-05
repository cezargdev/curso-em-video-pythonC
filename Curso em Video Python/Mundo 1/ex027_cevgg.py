from colorama import init
init()
nome = str(input('Digite seu nome completo: ')).strip()
nm = nome.split()
print(f'Seu primeiro nome é \033[36m{nm[0]}\033[m e seu ultimo é \033[34m{nm[-1]}\033[m')
