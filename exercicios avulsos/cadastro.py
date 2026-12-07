#exercicio de cadastro com try e except

nome=input('Digite seu nome: ')
idade=input('Digite sua idade: ')


try (f'{idade_int=int(idade)}'):
    print(f'Seu nome é {nome}.')
    print(f'Sua idade é {idade}.')

except ValueError:
    print('Erro: Você digitou um número invalido.')