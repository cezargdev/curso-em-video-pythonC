import colorama
colorama.init()
preço = float(input('Digite o valor do preço original: '))
desconto = float(input('Digite o valor do desconto: '))
porcentagem = preço * desconto
valordesconto = porcentagem/100
valorfinal = preço - valordesconto
print(f'Com o valor descontado sendo de {desconto}%,de R${preço:.2f},você tem \033[33mR${valordesconto:.2f}\033[m \n'
      f'de desconto,dando \033[32mR${valorfinal:.2f}\033[m para você pagar')
l = input('Progama terminado,pressione enter para sair')