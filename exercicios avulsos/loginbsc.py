#exercicio sobre um login com while

usuario_correto = 'admin'
senha_correta = '1234'
tentativas = 0
condiçao = True
#loops e condicionais 

while True:
    user = input('Digite o usuário: ')
    passw = input('Digite a senha: ')

    if tentativas >= 3:
        print('Acesso BLOQUEADO.')
        print('MUITAS TENTATIVAS.')

    else 
        user == usuario_correto and passw == '1234':
        print('Login realizado com sucesso!')
        condiçao = False

    else:
        print('Usuário ou senha incorretos.')
        tentativas += 1

    
 