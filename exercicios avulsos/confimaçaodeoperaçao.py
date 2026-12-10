#exercicio while e break

while True:

    confirma = input('Deseja confirmar a operação? S/N: ').upper()

    if confirma == 'S':
        print('Operação confirmada.')
        break
    
    elif confirma == 'N':
        print('Operação cancelada.')
        break

    else:
        print('Operação inválida.')



