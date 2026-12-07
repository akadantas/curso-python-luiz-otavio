#exercicio sobre sistema de saque bancario com a introduçao de try e except

nome=input('Digite o seu nome: ')
saldo=input('Digite o seu saldo, R$ ')
saque=input('Digite o valor do seu saque, R$ ')

try:
    saldo_float=float(saldo)
    saque_float=float(saque)

    if saque_float > saldo_float:
        print(f'O valor de saque não pode ser maior do que o seu saldo!!!')

    elif saque_float <= 0:
        print('O valor é inválido!!!')

    else:
        retirado = saldo_float - saque_float

        print(f'Olá, {nome}, seu saque foi efetuado com sucesso.')
        print(f'R${saque_float:.2f} foi sacado da sua conta.')
        print(f'Seu saldo atual é R${retirado:.2f}.')

except ValueError:
    print('Você precisa digitar um número valido.')
