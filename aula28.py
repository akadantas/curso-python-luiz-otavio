#exercicio aula 27

nome=input('Digite o seu nome: ')
idade=input(int('Idade: '))

if nome and idade:
    print(f'Seu nome é {nome}.')
    print(f'Sua idade é {idade}.')

    if ' ' in nome:
        print('Seu nome contem espaços.')

    else:
        print('Seu nome não contem espaços.')

    print(f'Seu nome tem {[len(variavel)]} letras.')