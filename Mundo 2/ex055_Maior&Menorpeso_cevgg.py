import colorama
colorama.init()
maior = 0
menor = 0
for pessoa in range (1, 6):
    peso = float(input(f'Qual é o peso da {pessoa}° pessoa?: '))
    if pessoa == 1:
        maior = peso
        menor = peso
    if peso > maior:
        maior = peso
    if peso < menor:
        menor = peso
print(f'A pessoa com o maior peso teve \033[43m{maior}Kg\033[m \n'
      f'E a pessoa que teve o menor peso teve \033[43m{menor}Kg.\033[m')
o = input('Pressione enter para sair')