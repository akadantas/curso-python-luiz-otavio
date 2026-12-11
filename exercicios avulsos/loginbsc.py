#exercicio sobre um login com while

usuario_correto = 'admin'
senha_correta = '1234'
tentativas = 0
login_realizado = False
#loops e condicionais 

while not login_realizado:
    user = input('Digite o usuário: ')
    passw = input('Digite a senha: ')

    if not login_realizado:
        print('Acesso BLOQUEADO.')
        print('MUITAS TENTATIVAS.')
        login_realizado = True
        
    elif user == usuario_correto and passw == senha_correta: 
        print('Login realizado com sucesso!')
        login_realizado = True
    else:
        print('Usuário ou senha incorretos.')
        tentativas += 1

    
