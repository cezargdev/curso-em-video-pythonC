import colorama
colorama.init()
sexo = str(input('Digite seu sexo[M/F]: ')).lower().strip()
if sexo != 'm' and sexo != 'f':
    r = str(input('\033[31mDados invalidos\033[m,Tentar novamente?[S/N]: ')).lower().strip()
    if r == 's':
        sexo = str(input('Digite seu sexo[M/F]: ')).lower().strip()
        while sexo != 'm' and sexo != 'f':
            r = str(input('\033[31mDados invalidos\033[m,Tentar novamente?[S/N]: ')).lower().strip()
            if r == 'n':
                exit()
            else:
                sexo = str(input('Digite seu sexo[M/F]: ')).lower().strip()
    else:
        exit()
if sexo == 'm' and sexo == 'f':
    print('\033[32mDados Coletados,Obrigado.\033[m')
else:
    print('\033[32mDados Coletados,Obrigado.\033[m')
o = input('Pressione enter para sair. ')