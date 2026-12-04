#exercicio validador de cupons

nome=input('Digite o seu nome: ')
cupom=input('Digite o seu codigo de cupom: ').upper()

if ' ' in cupom:
    print('Desconto negado!')
    print('Não deve haver espaços!!!')

elif "VIP" in cupom and '10' in cupom and ' ' not in cupom:
    print(5*'=' + 'RESULTADO' + '='*5)
    print(f'Nome: {nome}')
    print(f'Cupom: {cupom} ')
    print('Desconto: 10% concedido')

else:
    print('Desconto negado!')
