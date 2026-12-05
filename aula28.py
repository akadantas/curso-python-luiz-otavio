#exercicio aula 27

nome=input('Digite o seu nome: ')
idade=int(input('Idade: '))

if nome and idade:
    print(f'Seu nome é {nome}.')
    print(f'Sua idade é {id}.')

    if ' ' in nome:
        print('Seu nome contem espaços.')

    else:
        print('Seu nome não contem espaços.')

    print(f'Seu nome tem {len(nome)} letras.')
    print(f'A primeira letra do seu nome é {nome[0]}.')
    print(f'A ultima letra do seu nome é "{nome[-1]}".')

else:
    print('Você deixou campos vazios.')
