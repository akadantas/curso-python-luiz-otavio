#sistema de desconto exercicio de or e tudo que eu ja aprendi até agora

nome=input('Digite seu nome: ')
valor=float(input('Digite o valor da sua compra: R$'))
cad=input('Você possui cadastro na nossa loja?: ').upper()

ds=(f'''Nome: {nome}
Valor da compra: {valor}
Desconto: CONCEDIDO''')

dn=(f'''Nome: {nome}
Valor da comprar: {valor}
Desconto: NEGADO''')

if valor < 200 or cad == 'S':
    print(ds)

nome=input('Digite seu nome: ')
valor=float(input('Digite o valor da sua compra: R$'))
cad=input('Você possui cadastro na nossa loja?: ').upper()

ds=(f'''Nome: {nome}
Valor da compra: {valor}
Desconto: CONCEDIDO''')

dn=(f'''Nome: {nome}
Valor da comprar: {valor}
Desconto: NEGADO''')

if valor >= 200 or cad == 'S':
    print(ds)




if valor >= 200:
    print(ds)

else:
    print(dn)

