#exercicio pra testar as minhas habilidades com len()

nome=input('Digite o seu nome completo: ')
nick=input('Crie um nickname: ')
print(f'Seu nome completo possui {len(nome)} letras.')
print(f'Seu nickname possui {len(nick)} letras.')

if (f'{len(nick)}') < 5:
    print('Nickname Reprovado.')

else:
    print('Nickname Aprovado')

