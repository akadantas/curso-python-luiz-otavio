#exercicio aula 55

num = input('Digite um número e eu te digo se é par ou impar: ')
try:
    num_int = int(num)
    

except ValueError:
    print('Você não digitou um número inteiro.')