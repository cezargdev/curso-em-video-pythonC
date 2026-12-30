print('=-=-=-=-=-=-=-=-=-=-=PROGESSÃO ARITMÉTICA=-=-=-=-=-=-=-=-=-=-')
print('Ver 2.0')
primeiro_termo = int(input('Digite O Primeiro Termo: '))
razao = int(input('Digite A Razão: '))
cont = 1
termo_atual = primeiro_termo
print('Os 10 Primeiros Termos São:')
while cont <= 10:
    print('|', termo_atual, end= ' ')
    cont = cont + 1
    termo_atual = termo_atual + razao
Mais = int(input('Quantos termos quer adicionar mais?(Digite 0 se não quiser): '))
acul = 1
while acul <= Mais:
    print(termo_atual,end=' ')
    acul = acul + 1
    termo_atual = termo_atual + razao
o = input('Pressione enter para sair ')