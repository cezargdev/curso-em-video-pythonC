#AAm = Altura X Altura em Metros, 
import colorama
colorama.init()
print('Calculadora de Índice de Massa Corporal(IMC):')
peso = float(input('Qual Seu Peso?: '))
altura = float(input('Qual Sua Altura?: '))
AAm = altura * altura
imc = peso / AAm
print('\033[36mSTATUS:\033[m')
if imc <= 18.5:
    print(f'\033[31mVocê tem um IMC de {imc:.2f} e Abaixo do peso! \n'
          f'Ganhe Alguns Quilos!.')
elif imc <= 25:
    print(f'\033[32mVocê tem um IMC de {imc:.2f} e esta em Peso ideal! \n'
          f'Continue Assim!\033[m')
elif imc <= 30:
    print(f'\033[33mVocê tem um IMC de {imc:.2f} e esta com Sobrepeso! \n'
          f'Perca um pouco!\033[m')
elif imc <= 40:
    print(f'\033[35mVocê tem um IMC de {imc:.2f} e esta com Obesidade! \n'
          f'Perca Uns Quilos!\033[m')
else:
    print(f'Você tem um IMC de {imc:.2f} e esta com Obesidade Mórbida! \n'
          f'Perca Varios Quilos!')
o = input('Pressione enter para sair.')