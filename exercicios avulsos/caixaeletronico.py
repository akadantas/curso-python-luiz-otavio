#exercicio caixa eletronico
import os


saldo = 500

while True:

    try:
        menu = int(input(f'{'='*10}MENU{10*'='} \n' \
    'Consultar saldo: 1 \n' \
    'Sacar Dinheiro: 2 \n' \
    'Sair: 3 \n' \
    'R: '))

        if menu == 3:
            print('Saindo...')

        elif menu == 2:
            print(f'{10*'='}SAQUE{'='*10}')
            saque = int(input('Digite o valor do seu saque: R$'))

            if saque <= saldo:
                sacou = saque - saldo
                print(f'Saque de R${saque} efetuado com sucesso.')

        


    except ValueError:
        pass