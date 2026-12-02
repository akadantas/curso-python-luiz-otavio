import os

nome=input('Digite o nome do seu aluno: ')
n1=int(input('Digite a primeira nota: '))
n2=int(input('Digite a segunda nota: '))
freq=int(input('Digite sua frenquencia em porcentagem: '))
soma= n1 + n2
media= soma / 2

os.system('cls' if os.name == 'nt' else 'clear')


if media < 5 or freq < 75:
    resultado= 5*'=' + 'RESULTADO' + '='*5
    print(f'Aluno: {nome}')
    print(f'Média: {media}')
    print(f'Frequência: {freq}')
    print('Situação ---> REPROVADO')

elif media >= 5 and media < 7 and freq >= 75:
    resultado= 5*'=' + 'RESULTADO' + '='*5
    print(f'Aluno: {nome}')
    print(f'Média: {media}')
    print(f'Frequência: {freq}')
    print('Situação ---> RECUPERAÇÃO')

else:
    resultado= 5*'=' + 'RESULTADO' + '='*5
    print(f'Aluno: {nome}')
    print(f'Média: {media}')
    print(f'Frequência: {freq}')
    print('Situação ---> REPROVADO')