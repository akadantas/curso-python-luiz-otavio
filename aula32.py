#exercicio aula 55
#ex1
num = input('Digite um número e eu te digo se é par ou impar: ')
try:
    num_int = int(num)
    if num_int % 2:
        print('Seu numero é impar.')
    else:
        print('Seu número é par.')
except ValueError:
    print('Você não digitou um número inteiro.')

#ex2

hora = input('Digite a hora atual: ')
try:
    hora_int = int(hora)
    if hora_int >= 0 and hora_int <= 11:
        print('Bom Dia!')
    elif hora_int >= 12 and hora_int <= 17:
        print('Boa Tarde!')
    elif hora_int >= 18 and hora_int <= 23:
        print('Boa Noite')
    else:
        print('Hora inválida!')
except ValueError:
    print('Digite um número valido.')

#ex3

nome = input('Digite seu nome: ')

if len(nome) > 6:
    print(f'{nome}, seu nome é muito grande!!!')
elif len(nome) == 5 and len(nome) == 6:
    print(f'{nome}, seu nome é normal.')
else:
    print(f'{nome}, seu nome é pequeno.')