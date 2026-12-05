import colorama
colorama.init()
nome = 'Cezar'
cores = {'limpar':'\033[m' , 'azul':'\033[34m',
                         'azulclaro':'\033[36m', 'pretobranco':'\033[7;30m'}                    
print(f'Muito Prazer em te conhecer,{cores["azul"]}{nome}{cores["limpar"]}')