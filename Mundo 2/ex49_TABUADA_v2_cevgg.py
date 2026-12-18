print('==========TABUADA==========')
print('Versão 2.0')
tabuada = int(input('Digite o numero da Tabuada que você quer exibir: '))
print('----------')
for t in range (1, 10+1):
    tabuadacompleta = tabuada * t
    print(f'{tabuada} X {t} = {tabuadacompleta}')
print('----------')
o = input('pressione enter para sair.')