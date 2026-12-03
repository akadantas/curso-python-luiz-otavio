#exercicio basico de or

nome=input('Digite o seu nome: ')
idade=input('Digite sua idade: ')
intidade=int(idade)

if intidade < 18:
    auth=input('Você possui uma autorização? S/N: ').isupper()

    if intidade >= 18 or auth=='S':
        print(f'Nome: {Nome}')
        print('Acesso: PERMITIDO')


else:
    print(f'Nome: {nome}')
    print('Acesso: NEGADO')



