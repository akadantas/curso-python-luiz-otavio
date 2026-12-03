#aula sobre in e not in 
print(30 * '-')
nome=input('Digite uma palavra: ')
encontrar=input('Digite o que deseja encontar: ')

if encontrar in nome:
    print(f'{encontrar} está em {nome}.')

else:
    print(f'{'encontrar} não está em {nome}.')