#exercicio verficador de entrada usando o not 

nome=input('Digite seu nome: ')
idade=int(input('Digite sua idade: '))
ingresso=input('Você possui um ingresso? S/N: ').upper()

lista_convidados= 'N'

if not (idade  < 18) and (ingresso == 'S' or lista_convidados == 'S'):
    print('==== RESULTADO ====')
    print('Entrada permitida')

elif idade >= 18 and ingresso == 'N':
    lista_convidados=input('Você está na lista de convidados? S/N: ').upper()

    if lista_convidados == 'S':
        print('Entrada permitida.')

    else:
        print('Entrada negada.')

else: 
    print('Entrada negada.')








