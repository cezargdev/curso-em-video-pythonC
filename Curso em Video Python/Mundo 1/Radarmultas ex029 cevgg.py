velocidade = float(input('Digite a velocidade do carro(Km/h): '))
if velocidade > 80:
    calculo = (velocidade - 80) * 7
    print(f'\033[31mMULTADO!Você excedeu a velocidade limite de 80 km/h! \n'
          f'Você tera que pagar R${calculo}!\033[m')
else:
    print('\033[32mOk,você não excedeu a velocidade de 80 km/h! \n'
          'Continue Assim!\033[m')
o = input('\033[7mProgama Terminado,pressione enter para sair.\033[m')
