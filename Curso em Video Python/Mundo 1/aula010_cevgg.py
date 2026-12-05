import colorama
colorama.init()
n1 = float(input('Digite a primeira nota: '))
n2 = float(input('Digite a segunda nota: '))
m = (n1 + n2) / 2
print(f'A sua media foi {m:.1f}.') 
if m >= 6:
    print('\033[32mParabens! Você passou! APROVADO.\033[m')
else:
    print('\033[31mVocê não passou. REPROVADO.\033[m')
o = input('Progama terminado,pressione enter para sair.')


