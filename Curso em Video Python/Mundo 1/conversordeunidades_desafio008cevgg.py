from colorama import init
init()
n1 = float(input('Digite um valor em metros: '))
km = n1/1000
hm = n1/100
dam = n1/10
dm = n1*10
cm = n1*100
mm = n1*1000
print(f'\033[4mos valores convertidos são:\033[m \n'
      f'\033[7mQuilômetros:{km} \033[m \n'
      f'\033[7mHectômetros:{hm} \033[m \n'
      f'\033[7mDecâmetros:{dam} \033[m \n'
      f'\033[7mMetros:{n1} \033[m \n'
      f'\033[7mDecimetros:{dm} \033[m \n'
      f'\033[7mCentimetros:{cm} \033[m \n'
      f'\033[7mMilimetros:{mm} \033[m \n')
l = input('progama finalizado,pressione enter para sair')
exit()
