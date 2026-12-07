#exercicio de cadastro com try e except

nome=input('Digite seu nome: ')
idade=input('Digite sua idade: ')

try:
    idade_int=int(idade)
    print(f'Seu nome é {nome}.')
    print(f'Sua idade é {idade_int}.')

except ValueError:
    print('Erro: Você digitou um número invalido.')