#Exercicio if elif e else
import os

nome=input('Digite o seu nome: ')
carro=input('Digite o modelo do seu carro: ')
horas=input('Digite quantas horas o seu carro ficou estacionado: ')
horasint=int(horas)

os.system("cls" if os.name == "nt" else "clear")

if horasint < 0:
    print('TEMPO INVÁLIDO')

elif horasint >= 11:
    print(f'Nome: {nome}')
    print(f'Modelo do carro: {carro}')
    print('TEMPO PROLONGADO')
    print(f'Valor a pagar: R$40')

elif horasint >= 6:
    print(f'Nome: {nome}')
    print(f'Modelo do carro: {carro}')
    print('Valor a pagar: R$25')

elif horasint >= 4:
    print(f'Nome: {nome}')
    print(f'Modelo do carro: {carro}')
    print('Valor a pagar: R$15')

elif horasint >= 2:
    print(f'Nome: {nome}')
    print(f'Modelo do carro: {carro}')
    print(f'Valor a pagar: R$10')


elif horasint == 0:
    print('TEMPO INVÁLIDO')

else:
    print(f'Nome: {nome}')
    print(f'Modelo do carro: {carro}')
    print(f'Valor a pagar: R$5')


