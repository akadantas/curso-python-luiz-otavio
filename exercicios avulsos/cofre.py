#exercicio cofre

while True:
    senha = '1234'
    s = input('Digite a senha do cofre: ')

    if s == senha:
        break

    else:
        print('Senha incorreta.')

print('Senha correta')