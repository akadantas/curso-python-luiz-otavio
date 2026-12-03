#exercicio verficador de entrada usando o not 

nome=input('Digite seu nome: ')
idade=int('Digite sua idade: ')
ingresso=input('Você possui um ingresso? S/N: ').upper()

ingresso= 'N'
lista_convidados= 'N'

if not (idade  <= 18) or ingresso == 'S':
    print('==== RESULTADO ====')
    print('Entrada permitida')


