#exercicio sobre um programa de assistencia tecnica

#Cadastro do cliente

nome=input('Digite o nome do seu cliente: ')
telefone=input('Digite o telefone do cliente: ')
dispositivo=input('Qual o tipo de aparelho do seu cliente?\n\
[1] Celular\n[2] Notebook\n[3] Tablet\n \
R: ')

#variaveis do dispositivo
celular='1'
notebook='2'
tablet='3'

try:
    if dispositivo != '1' and dispositivo != '2' and dispositivo != '3':
        print('Dispositivo inválido!!!')
    else:
        True
        
    if len(nome) >= 3:
        True
    else:
        print('Nome invalido. Digite um nome com no minimo 3 letras.')

    if len(telefone) == 11 and telefone .isdigit():
            print('foi')
    else:
        print('invalido')

except VallueError:
     print('')

