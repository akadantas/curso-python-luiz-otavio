#contador exercicio 

contador = 0 

while contador < 30:
    contador += 5
    print(f'Pontuação: {contador}')

saldo = 100

while saldo > 0:

    saque = int(input('Quanto você deseja sacar?: '))
    saldo_atualizado = saldo - saque
    print(f'Saldo: {saldo_atualizado}')

    if saldo <= 0:
        print(saldo_atualizado)
        print('Saldo insuficiente!')

