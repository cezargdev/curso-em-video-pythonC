import colorama
colorama.init()
kmrodados = float(input('Quantos quilômetros com o carro foram percorridos?: '))
diasalugados = int(input('Quantos dias ele foi alugado?: '))
pago = (kmrodados * 0.15) + (diasalugados * 60)
print(f'Tendo alugado \033[36m{diasalugados}\033[m dias, e rodado \033[36m{kmrodados}\033[m km \n'
      f'você tera que pagar \033[33mR${pago:.2f}\033[m .')
l = input('Progama terminado,pressione enter para sair')
