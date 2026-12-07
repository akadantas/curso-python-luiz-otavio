#exercicio sobre sistema de saque bancario com a introduçao de try e except

nome=input('Digite o seu nome: ')
saldo=input('Digite o seu saldo, R$ ')
saque=input('Digite o valor do seu saque, R$ ')

try:
    saldo=input('Digite o seu saldo, R$ ')
    saque=input('Digite o valor do seu saque, R$ ')

    saldo_float=float(saldo)
    saque_float=float(saque)

    if saque_float > saldo_float:
        print(f'O valor de saque não pode ser maior do que o seu saldo!!!')

    elif saque <= 0:
        print('O valor é inválido!!!')

    else:
        retirado = saque_float - saldo_float

        print(f'Olá, {nome}, seu saque foi efetuado com sucesso.')
        print(f'R${saque_float} foi sacado da sua conta.')
        print(f'Seu saldo atual é R${saldo_float}.')

except ValueError:
    print('Você precisa digitar um número valido.')
