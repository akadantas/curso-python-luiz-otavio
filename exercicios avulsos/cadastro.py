#exercicio de cadastro com try e except

nome=input('Digite seu nome: ')
idade=input('Digite sua idade: ')
idade_int=int(idade)

try:
    print(f'Seu nome é {nome}.')
    print(f'Sua idade é {idade}.')

except ValueError:
    print('Erro: Você digitou um número invalido.')