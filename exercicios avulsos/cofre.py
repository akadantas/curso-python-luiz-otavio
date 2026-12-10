#exercicio cofre
senha = '1234'
tentativas = 3
while True:

    s = input('Digite a senha do cofre: ')

    if s == senha:
        break

    else:
        print('Senha incorreta.')
        

print('Senha correta')