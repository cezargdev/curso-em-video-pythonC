cont = 0
soma = 0
for n in range (0, 6):
    n1 = int(input('Digite um Numero: '))
    if n1 % 2 == 0:
        cont = cont + 1
        soma = soma + n1
print(f'Você informou {cont} numeros pares e a soma foi {soma}')
o = input('pressione enter para sair')