import colorama
colorama.init()
reverso = ''
frase = str(input('Digite a frase: ')).strip().lower().replace(' ',"")
count = len(frase)
for n in range (count - 1,+ -1, -1):
    reverso = reverso + frase[n]
if reverso == frase:
    print('\033[32mA Frase digitada é um Palindromo!\033[m')
else:
    print('\033[31mA Frase não é um Palindromo!\033[m')
o = input('pressione enter para sair.')