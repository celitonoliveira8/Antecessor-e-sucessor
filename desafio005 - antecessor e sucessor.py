while True:
    n1 = input('Digite um número (ou digite sair para encerrar): ')
    if n1.lower() == 'sair':
        break

    n2 = int(n1)
    n3 = n2 - 1
    n4 = n2 + 1
    print('O antecessor deste número é: {}\nE o sucessor deste número é: {}'.format(n3, n4))