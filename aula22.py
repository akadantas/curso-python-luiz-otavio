#exercicio basico de or

nome=input('Digite o seu nome: ')
idade=input('Digite sua idade: ')
intidade=int(idade)
permitido=(f'''==== RESULTADO ====
Nome: {nome}
Acesso: PERMITIDO''')


if intidade >=18 or auth=='S':

    auth=input('Você possui uma autorização? S/N: ').upper()


else:
    print('==== RESULTADO ====')
    print(f'Nome: {nome}')
    print('Acesso: NEGADO')



