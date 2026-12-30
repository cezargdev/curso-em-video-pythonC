while True:
    print('='*20)
    tabuada = int(input('Quer ver a tabuada de qual valor?(0 para terminar): '))
    print('='*20)
    if tabuada <= 0:
        break
    for cont in range (1, 11):
        print(f'{tabuada} X {cont} = {tabuada*cont}')
i = input()