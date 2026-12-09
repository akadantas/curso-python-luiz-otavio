#exercicio aula 55

num = input('Digite um número e eu te digo se é par ou impar: ')
try:
    num_int = int(num)
    if num_int % 1:
        print('Seu numero é par.')
    else:
        print('Seu número é impar.')
except ValueError:
    print('Você não digitou um número inteiro.')