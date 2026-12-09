#anon significa ano de nascimento,aal significa ano de alistamento militar, e af significa  anos faltando,
import colorama
colorama.init()
anon = int(input('Digite o ano de nascimento da pessoa: '))
anoatual = 2026
idade = anoatual - anon
if idade < 18:
    aal = anon + 18
    af = aal - anoatual
    print(f'\033[32mVocê tem {idade},ainda devera se alistar,faltam \n'
          f'{af} anos e você ira se alistar em {aal}\033[m')
elif idade == 18:
    print('\033[33mVocê devera se alistar este ano IMEDIATAMENTE!\033[m')
else:
    ap = idade - 18
    aalp = anoatual - ap
    print(f'\033[31mVocê tem {idade} anos, seu alistamento foi a {ap} anos \n'
          f'e era pra ser em {aalp}.\033[m')
o = input('Pressione enter para sair.')