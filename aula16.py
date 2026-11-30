#Uso do if, elif e else

#exercicio basico sobre 

nome=input('Digite o seu nome: ')
pontos=input('Digite a quantidade de pontos que você tem: ')
pontosint=int(pontos)

if pontosint < 0:
    print('Pontuação invalida...')

elif pontosint >=0:
    classi='Iniciante'
    print(f'Nome: {nome}')
    print(f'Classificação: {classi}')

elif pontosint >=100:
    print(f'Nome: {nome}')
    print('Classificação: Intermediario')

elif pontosint >=500:
    print(f'Nome: {nome}')
    print('Classificação: Avançado')

elif pontosint >=1000:
    print(f'Nome: {nome}')
    print('Classificação: Especialista')

else:
    print(f'Nome: {nome}')
    print('VOCÊ É UM LENDÁRIO :[]')