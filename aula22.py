#exercicio basico de or

nome=input('Digite o seu nome: ')
idade=input('Digite sua idade: ')

if idade < 18:
    auth=input('Você possui uma autorização? S/N: ').isupper()

        if idade >= 18 or auth=='S':
                print('FUNCIONA')
