from colorama import init
init()
ncidade = str(input('Digite o nome da sua Cidade que nasceu: ')).title().strip()
b = 'Santo' in ncidade
print('Sua cidade tem \033[36mSanto?\033[m:' , b)
o = input('Progama terminado,Pressione Enter para sair.')

