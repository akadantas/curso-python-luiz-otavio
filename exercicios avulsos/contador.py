#contador exercicio 

contador = 0 

while contador < 30:
    contador += 5
    print(f'Pontuação: {contador}')

saldo = 100

while saldo > 0:
    saque = int(input('Quanto você deseja sacar?: '))

    if saque > saldo:
        print('Saldo insuficiente!')

    else:
        
        saldo -= saque
        print(f'Saldo: {saldo}')

    if saldo <= 0:
        print('Conta sem saldo')

