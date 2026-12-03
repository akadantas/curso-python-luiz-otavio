#exercicio basico de or

nome=input('Digite o seu nome: ')
idade=input('Digite sua idade: ')
intidade=int(idade)
permitido=(f'''==== RESULTADO ====
Nome: {nome}
Acesso: PERMITIDO''')
auth=input('')

if intidade < 18:
    auth=input('Você possui uma autorização? S/N: ').upper()

if auth=='S' or intidade >= 18:
        print(permitido)


else:
    print('==== RESULTADO ====')
    print(f'Nome: {nome}')
    print('Acesso: NEGADO')



