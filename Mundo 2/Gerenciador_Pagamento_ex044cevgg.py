import colorama
colorama.init()
print('CZG2 BANK INSTITUÇÕES DE PAGAMENTO E LTDA VERSÃO 2.1.003.223.11.90.7.XXXZEX')
preço = float(input('Qual é o preço?: '))
metodopagamento = int(input('Qual é a forma de pagamento?: \n'
                            '[1] Para Dinheiro Físico \n'
                            '[2] Para Cartão de de Débito \n'
                            '[3] Para Cartão de Credito.'))
if metodopagamento == 1:
    porcentagem = preço * 10
    divisao = porcentagem / 100
    valorfinal = preço - divisao
    print(f'\033[32mVocê Ganhou Um Desconto De 10%! \n'
          f'O Preço Final Ficara R${valorfinal:.2f}\033[m')
elif metodopagamento == 2:
    porcentagem1 = preço * 5
    divisao1 = porcentagem1 / 100
    valorfinal1 = preço - divisao1
    print(f'\033[32mVocê Ganhou um Desconto de 5%! \n'
          f'O preço final ficara R${valorfinal1:.2f}\033[m')
elif metodopagamento == 3:
    vezes = int(input('Em quantas vezes você vai parcelar?: '))
    if vezes <= 2:
         parcela = preço / vezes
         print(f'Com {vezes}x De Parcela,O Preço ficara R${parcela:.2f}')
    else:
        porcentagem2 = preço * 20
        divisao2 = porcentagem2 / 100
        valortotal2 = preço + divisao2
        valorparcela = valortotal2 / vezes
        print(f'Com {vezes}x Parcelados,O Valor de cada parcela sera R${valortotal2:.2f} \n'
              f'O preço final ficara R${valorparcela:.2f}')
o = input('Pressione enter para sair.')