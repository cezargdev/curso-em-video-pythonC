nome = str(input('Quaal é seu nome?: ')).strip().title()
if nome == 'Cezar':
    print('Que belo nome!')
elif nome in ('Pedro' , 'João' , 'Maria' , 'Ana' , 'Alice' , 'Miguel' , 'Enzo'):
    print('Seu nome é bem popular no Brasil!')
elif nome == 'Lavinia':
    print('Você é absurdamente Chata,idiota e fofoqueira!Não merece estar no mundo,mas...')
else:
    print('Seu nome é normal.')
print(f'Tenha um bom dia,{nome}.')