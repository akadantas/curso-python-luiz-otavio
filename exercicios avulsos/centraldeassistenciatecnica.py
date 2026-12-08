#exercicio sobre um programa de assistencia tecnica

#Cadastro do cliente

nome=input('Digite o nome do seu cliente: ')
telefone=input('Digite o telefone do cliente: ')
dispositivo=str(input('Qual o tipo de aparelho do seu cliente?\n\
[1] Celular\n[2] Notebook\n[3] Tablet\n \
R: '))

#variaveis do dispositivo
'1'=='celular'
'2'=='notebook'
'3'=='tablet'

if dispositivo != '1' or dispositivo != '2' or dispositivo != '3':
    print('Tá errado.')
    
else:
    print('foi')

