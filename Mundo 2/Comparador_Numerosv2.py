n1 = int(input('Digite um valor para comparação: '))
n2 = int(input('Digite outro valor para comparacão: '))
if n1 > n2:
    print(f'O Numero {n1} é maior que {n2}.')
elif n2 > n1:
    print(f'O Numero {n2} é maior que {n1}.')
else:
    print('Os 2 numeros são iguais.')
o = input('Pressione enter para sair.')