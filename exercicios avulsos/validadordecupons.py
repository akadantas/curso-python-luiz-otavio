#exercicio validador de cupons

nome=input('Digite o seu nome: ')
cupom=input('Digite o seu codigo de cupom: ')

cup='vip10' or 'VIP10'

if cup in cupom:
    print(5*'=' 'RESULTADO' 5*'=')
    print(f'Nome: {nome}')
    print(f'Cupom: {cupom} ')
    print('Desconto: 10"%" concedido')

else:
    print()
