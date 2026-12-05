import colorama
colorama.init()
n1 = int(input('Digite um numero: '))
n2 = int(input('Digite outro numero: '))
s = n1+n2
sbtç = n1-n2
m = n1*n2
d = n1/n2
p = n1**2
di = n1//n2
r = n1%n2
print(f'\033[44mA soma de {n1} e {n2} vale {s} \033[m  \n'
      f'\033[44mA subtração {sbtç},a multiplicação {m} \033[m \n'
      f'\033[44ma divisão {d:.3},a potencia {p},a divisão exata {di} \033[m \n'
      f'\033[44me o resto da divisão é {r}.\033[m') 
l = input('progama terminado,pressione enter para sair')
exit()
