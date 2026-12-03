#exercicio basico de or

nome=input('Digite o seu nome: ')
idade=input('Digite sua idade: ')
intidade=int(idade)
auth= 'N'

permitido=(f'''==== RESULTADO ====
Nome: {nome}
Acesso: PERMITIDO''')

negado=(f'''==== RESULTADO ====
Nome: {nome}
Acesso: NEGADO''')

if intidade < 18:
    auth=input('Você possui uma autorização? S/N: ').upper()

if intidade >= 18 or auth == 'S':
    print(permitido)

else:
    print(negado)



