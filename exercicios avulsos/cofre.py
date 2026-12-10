#exercicio cofre

condicao = True

while True:
    senha = '1234'
    s = input('Digite a senha do cofre: ')

    if s == senha:
        condicao = False
        break

    else:
        print('Senha incorreta.')

print('Senha correta')