#exercicio validador de cupons

nome=input('Digite o seu nome: ')
cupom=input('Digite o seu codigo de cupom: ').upper()

if ' ' not in cupom and "VIP" in cupom and '10' in cupom:
    print(5*'=' + 'RESULTADO' + '='*5)
    print(f'Nome: {nome}')
    print(f'Cupom: {cupom} ')
    print('Desconto: 10% concedido')

elif ' ' in cupom:
    print('Desconto negado!')
    print('Não deve haver espaços!!!')
else:
    print('Desconto negado!')

#in e not in procura partes no texto, exemplo: mesmo colocando VIP10promo ai é seria concedido o desconto
#e tambem seria concedido vip10PROMO