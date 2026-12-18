# MathSheet: ar = area retangulo,b = base,h = altura,aq = area quadrado,
# ap = area paralelogramo,at = area triangulo, atrap = area trapezio,al = area losango
# a = altura,b = comprimento, c = largura,V = Volume,Vc = Volume Cubo
# Vtri = Volume Triangular, abc = altura,comprimento e largura,btri = Base triangular
# htri = Altura Triangular,hpri = altura do prisma,at = area total,atc = area total cubo
# att = area total triangulo,ab = area base,al = area lateral
print('==========CALCULADORA DE AREA E VOLUME==========')
print('Versão 2.0')
r = 'S'
while r == 'S':
    n1 = int(input('Escolha qual é o poligino \n'
                   'que você quer descobrir a area \n'
                   '[1] Para Retângulo \n'
                   '[2] Para Quadrado \n'
                   '[3] Para Paralelogramo \n'
                   '[4] Para Triangulo \n'
                   '[5] Para Trapézio \n'
                   '[6] Para Losango \n'
                   'E Se Quiser \n'
                   '[7] Para o Volume: '))
    if n1 == 1:
        b = float(input('Digite o valor da base: '))
        h = float(input('Digite o valor da altura: '))
        ar = b * h
        print(f'A Area do retângulo é {ar} cm²')
    elif n1 == 2:
        b = float(input('Digite o valor da base: '))
        aq = b ** 2
        print(f'A area do Quadrado é {aq} cm²')
    elif n1 == 3:
        b = float(input('Digite o valor da base: '))
        h = float(input('Digite o valor da altura: '))
        ap = b * h
        print(f'A area do Paralelogramo é {ap} cm²')
    elif n1 == 4:
        b = float(input('Digite o valor da base: '))
        h = float(input('Digite o valor da altura: '))
        at = (b * h) / 2
        print(f'A area do Triangulo é {at} cm²')
    elif n1 == 5: 
        bmaior = float(input('Digite o valor da Base Maior: '))
        bmenor = float(input('Digite o valor da Base Menor: '))
        h = float(input('Digite o valor da altura: '))
        atrap = (bmaior + bmenor) * h / 2
        print(f'A area do Trapezio é {atrap} cm²')
    elif n1 == 6:
        Dmaior = float(input('Digite o valor do Diagonal Maior: '))
        dmenor = float(input('Digite o valor do Diagonal Menor: '))
        al = (Dmaior / 2) * (dmenor / 2) / 2 * 4
        print(f'A area do Losango é {al} cm²')
    elif n1 == 7:
        n2 = int(input('Selecione qual solido geometrico \n'
                       'Quer descobrir o volume: \n'
                       '[1] Para Bloco Retangular \n'
                       '[2] Para Cubo \n'
                       '[3] Para Prisma Triangular \n'
                       '[4] Para Volume Geral(Pentagonal,hexagonal e etc...) \n'
                       '[5] Para Area Totais'
                       '[6] Para Medida de capacidade em Litros: '))
        if n2 == 1:
            a = float(input('Digite o valor da Altura: '))
            b = float(input('Digite o valor do Comprimento: '))
            c = float(input('Digite o valor da Largura: '))
            V = a * b * c
            print(f'O Volume do Bloco retangular é {V} cm²')
        elif n2 == 2:
            abc = float(input('Digite o valor da Altura,Largura e Comprimento(O Cubo tem todas as suas faces iguais \n'
                              'então so precisa que um valor é dado para os 3 ao mesmo tempo): '))
            Vc = abc ** 3
            print(f'O volume do Cubo é {abc} cm³')
        elif n2 == 3:
            btri = float(input('Digite o valor da Base: '))
            htri = float(input('Digite o valor da Altura: '))
            hpri = float(input('Digite a Altura do Prisma Inteiro: '))
            Vtri = btri * htri / 2 * hpri
            print(f'O Volume do Prisma Triangular é {vtri} cm³')
        elif n2 == 4:
            abase = float(input('Digite a Area da Base: '))
            h1 = float(input('Digite a Altura: '))
            V1 = abase * h1
            print(f'O Volume Do Prisma Reto é {V1} cm³')
        elif n2 == 5:
            n3 = int(input('Digite qual prisma você quer descobrir a area total: \n'
                           '[1] Para Bloco Retangular \n'
                           '[2] Para Cubo \n'
                           '[3] Para Prisma Triangular: \n'))
            if n3 == 1:
                a = float(input('Digite um valor a face A: '))
                b = float(input('Digite um valor a face B: '))
                c = float(input('Digite um valor a face C: '))
                at = 2 * (a * b + a * c + b * c)
                print(f'A Area total do Bloco Retangular é {at} cm²')
            elif n3 == 2:
                a1 = float(input('Digite a medida da aresta: '))
                atc = 6 * a1 ** 2
                print(f'A area total do Cubo é {atc} cm²')
            elif n3 == 3:
                ab = float(input('Digite a area da base: '))
                al = float(input('Digite a area da lateral: '))
                att = 2 * ab + al
                print(f'A area total da base é {att} cm²')
        elif n2 == 6:
            n4 = int(input('Escolha a opção de conversão: \n'
                           '[1] para Litros a miliLitros e kiloLitros \n'
                           '[2] para medida de capacidade: '))
            if n4 == 1:
             l = float(input('Digite os Litros: '))
             kl = l / 1000
             hl = l / 100
             dal = l / 10
             dl = l * 10
             cl = l * 100
             ml = l * 1000
             print(f'Quilolitro:{kl} \n'
                   f'Hectolitro:{hl} \n'
                   f'Decalitro:{dal} \n'
                   f'Litro:{l} \n'
                   f'Decilitro:{dl} \n'
                   f'Centilitro:{cl} \n'
                   f'Mililitro:{ml} \n')
            elif n4 == 2:
                n5 = float(input('Escolha a unidade: \n'
                                 '[1] Para Metros Cubicos \n'
                                 '[2] Para Decimetros Cubicos \n'
                                 '[3] Para Centimetros Cubicos: \n'))
                if n5 == 1:
                    m3 = float(input('Digite o valor em Metros Cubicos: '))
                    l1 = m3 * 1000
                    print(f'A Capacidade é de {l1} Litros.')
                elif n5 == 2:
                    dm3 = float(input('Digite a capacidade em Decimetros Cubicos: '))
                    print(f'A Capacidade é de {dm3} litros.')
                elif n5 == 3:
                    cm3 = float(input('Digite o valor em Centimetros Cubicos: '))
                    l2 = cm3 / 1000
                    print(f'A Capacidade é de {l2} Litros.')
    else:
        print('ERRO,NÃO FOI POSSIVEL REALIZAR. \n'
              'CDE:00000897643XXX')
    r = str(input('Quer Fazer outra conta?[S/N]: ')).upper()       