mulheres = 0
maior = 0
idadeS = 0
pessoa_mais_velha = ''
for i in range (1, 5):
    print(f'----- {i}° PESSOA -----')
    nome = str(input('Nome: '))
    idade = int(input('Idade: '))
    sexo = str(input('Sexo [M/F]: ')).upper()
    idadeS = idadeS + idade
    if i == 1 and sexo == 'M':
        maior = idade
    if idade > maior and sexo == 'M':
        maior = idade
        pessoa_mais_velha = nome
    if sexo == 'F' and idade < 20:
        mulheres = mulheres + 1   
media_grupo = idadeS / 4
if pessoa_mais_velha == '' or maior == 0:
    print(f'A media da idade do grupo inteiro é {media_grupo} \n'
      f'Não há homens neste grupo \n'
      f'E ao todo são {mulheres} mulheres que são menor de 20 anos.')
else:
    print(f'A media da idade do grupo inteiro é {media_grupo} \n'
      f'O homem mais velho desse grupo tem {maior} anos e se chama {pessoa_mais_velha} \n'
      f'E ao todo são {mulheres} mulheres que são menor de 20 anos.')
o = input('Pressione enter para sair')