#exercicio de compras em uma loja com o uso possivel de cupons
import os


nome=input('Digite seu nome: ')
valor=float(input('Digite o valor da sua compra R$: '))
cupom=input('Digite o codigo do seu cupom: ').upper()

desconto10= valor * 0.10
desconto10p= valor - desconto10

desconto5= valor * 0.05
desconto5p= valor - desconto5

os.system("cls" if os.name == "nt" else "clear")

if 'VIP' in cupom and '10' in cupom and ' ' not in cupom:
    desc= desconto10p
    print('Você conseguiu um desconto de 10%.')
    print(f'{nome} sua compra custou R${valor:.2f}.')
    print(f'Valor descontado: R${desconto10:.2f}')
    print(f'Valor total com desconto R${desc:.2f}')

elif valor >= 200:
    desc= desconto5p
    print('Você conseguiu um desconto de 5%.')
    print(f'{nome} sua compra custou R${valor:.2f}.')
    print(f'Valor descontado: R${desconto5:.2f}')
    print(f'Valor total com desconto R${desc:.2f}')

else:
    print('Seu cupom é invalido ou sua compra não atingiu os requisitos.')
    print(f'{nome} sua compra custou {valor:.2f}.')
    print(f'Valor descontado: R$0')
    print(f'Valor total com desconto: R${valor#exercicio de compras em uma loja com o uso possivel de cupons
import os


nome=input('Digite seu nome: ')
valor=float(input('Digite o valor da sua compra R$: '))
cupom=input('Digite o codigo do seu cupom: ').upper()

desconto10= valor * 0.10
desconto10p= valor - desconto10

desconto5= valor * 0.05
desconto5p= valor - desconto5

os.system("cls" if os.name == "nt" else "clear")

if 'VIP' in cupom and '10' in cupom and ' ' not in cupom:
    desc= desconto10p
    print('Você conseguiu um desconto de 10%.')
    print(f'{nome} sua compra custou R${valor:.2f}.')
    print(f'Valor descontado: R${desconto10:.2f}')
    print(f'Valor total com desconto R${desc:.2f}')

elif valor >= 200:
    desc= desconto5p
    print('Você conseguiu um desconto de 5%.')
    print(f'{nome} sua compra custou R${valor:.2f}.')
    print(f'Valor descontado: R${desconto5:.2f}')
    print(f'Valor total com desconto R${desc:.2f}')

else:
    print('Seu cupom é invalido ou sua compra não atingiu os requisitos.')
    print(f'{nome} sua compra custou {valor:.2f}.')}')