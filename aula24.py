#aula sobre in e not in 
print(30 * '-')
nome=input('Digite uma palavra: ').upper()
encontrar=input('Digite o que deseja encontar: ').upper()
print(30 * '-')

if encontrar in nome:
    print(f'"{encontrar}" está em {nome}.')

else:
    print(f'"{encontrar}" não está em {nome}.')