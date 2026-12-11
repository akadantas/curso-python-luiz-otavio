#contador exercicio 

contador = 0 

while contador < 30:
    contador += 5
    print(f'Pontuação: {contador}')

saldo = 100

while saldo > 0:

    print(saldo)
    saque = input('Quanto você deseja sacar?: ')

    if saldo < 0:
        print(saldo)
        print('Saldo insuficiente!')
