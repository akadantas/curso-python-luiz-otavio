#exercicio basico de or

nome=input('Digite o seu nome: ')
idade=input('Digite sua idade: ')
intidade=int(idade)
permitido=print('==== RESULTADO ====')
        print(f'Nome: {Nome}')
        print('Acesso: PERMITIDO')

if intidade < 18:
    auth=input('Você possui uma autorização? S/N: ').isupper()

    if auth=='S' or intidade >= 18:
        print(permitido)


else:
    print('==== RESULTADO ====')
    print(f'Nome: {nome}')
    print('Acesso: NEGADO')



