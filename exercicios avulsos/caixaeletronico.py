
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
    'Depositar: 3 \n' \
    'Sair: 4 \n' \
    'R: '))
        
        os.system("cls" if os.name == "nt" else "clear")

        if menu == 4:
            print('Saindo...')
            break

        elif menu == 3:
            print(f'{10*'='}DEPOSITO{'='*10}')
            deposito = int(input('Quanto você deseja depositar: R$'))
        
            if deposito >= 1:
                print(f'Valor de R${deposito} depositado com sucesso!!!')
                saldo += deposito

            else:
                print('Você não pode depositar um valor negativo ou igual a zero.')
            
        elif menu == 2:
            print(f'{10*'='}SAQUE{'='*10}')
            saque = int(input('Digite o valor do seu saque: R$'))

            if saque <= 0:
                print('Você não pode sacar um valor inexistente.')

            elif saque > saldo:
                print('Você não pode sacar um valor maior do que o seu saldo.')

            elif saque <= saldo:
                saldo -= saque
                print(f'Saque de R${saque} efetuado com sucesso.')

        elif menu == 1:
            print(f'{'='*10}CONSULTAR SALDO{'='*10}')
            print(f'Saldo atual: R${saldo}')

        else:
            print('Você digitou um número inválido!')

    
    except ValueError:
        print('Digite um NÚMERO!!!')