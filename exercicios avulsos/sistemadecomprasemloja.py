#exercicio de compras em uma loja com o uso possivel de cupons

nome=input('Digite seu nome: ')
valor=float(input('Digite o valor da sua compra R$: '))
cupom=input('Digite o codigo do seu cupom: ').upper()

desconto5= valor * 0.05
desconto5p= valor - desconto5

desconto10= valor * 0.10
desconto10p= valor - desconto10

if valor>= 1 and 'VIP' in cupom and '10' and ' ' not in cupom:
    desc= desconto10p
    print('Você conseguiu um desconto de 5%.')
    print(f'{nome} sua compra custou {valor}.')
    print(f'Valor total com desconto R${desc}')
    
if valor >= 200:
    desc= desconto5p
    print('Você conseguiu um desconto de 5%.')
    print(f'{nome} sua compra custou {valor}.')
    print(f'Valor total com desconto R${desc}')

el

else:
    print('Seu cupom é invalido ou sua compra não atingiu os requisitos.')
    print(f'{nome} sua compra custou {valor}.')