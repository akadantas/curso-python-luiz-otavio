#exercicio cofre
senha = '1234'
tentativas = 3
while True:

    s = input('Digite a senha do cofre: ')

    if s == senha:
        print('Senha correta')
        break

    else:
        print('Senha incorreta.')
        tentativas -= 1
        

        if tentativas <= 0:
            print('Limite de tentativas atingido.')
            break
        print(f'Ainda restam {tentativas} tentativas.')