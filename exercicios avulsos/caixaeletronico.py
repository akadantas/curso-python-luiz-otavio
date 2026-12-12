
#biblioteca
import os

#variaveis
saldo = 500

#loop
while True:
    try:
        menu = int(input(f'{'='*10}MENU{10*'='} \n' \
    'Consultar saldo: 1 \n' \
    'Sacar Dinheiro: 2 \n' \
    'Sair: 3 \n' \
    'R: '))
        
        os.system("cls" if os.name == "nt" else "clear")

        if menu == 3:
            print('Saindo...')
            break
            
        elif menu == 1:
            print(f'{'='*10}CONSULTAR SALDO{'='*10}')
            print(f'Saldo atual: {saldo_atual}')

        elif menu == 2:
            print(f'{10*'='}SAQUE{'='*10}')
            saque = int(input('Digite o valor do seu saque: R$'))

            if saque <= saldo:
                saldo_atual = saldo - saque
                saldo_atual = saldo
                print(f'Saque de R${saldo} efetuado com sucesso.')

            else:
                print('SALDO INVÁLIDO')

        else:
            print('Você digitou um número inválido!')

    
    except ValueError:
        print('Digite um NÚMERO!!!')