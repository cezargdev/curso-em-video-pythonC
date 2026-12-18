print('=========================')
print('   10 TERMOS DE UMA PA')
print('=========================')
primeirotermo = int(input('Digite o Primeiro Termo: '))
razao = int(input('Digite a Razão: '))
for r in range (0, 9):
    primeirotermo = primeirotermo
    print(primeirotermo,end = '-')
    primeirotermo = primeirotermo + razao
print(primeirotermo)
o = input('Pressione enter para sair')