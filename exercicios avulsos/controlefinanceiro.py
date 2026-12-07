#exercicio sobre um programa de controle financeiro controle financeiro

import os

LIMPAR_TERMINAL = os.system('cls' if os.name == 'nt' else 'clear')

nome = input('Digite o seu nome: ')
salario_mensal = input('Digite seu salário mensal R$')
aluguel = input('Digite o valor do seu aluguel R$')
alimento = input('Digite o valor que você gasta com alimentos por mês R$')
contas = input('Digite o valor das suas despesas gerais \
água, luz, gás e etc em R$')
transporte = input('Digite o quanto você gasta com transporte R$')
lazer = input('Digite o valor que você gasta com lazer R$ ')

LIMPAR_TERMINAL

try:
    float_salario = float(salario_mensal)
    float_geral = float(aluguel) + float(alimento) + float(contas) + float(lazer) + float(transporte)
    
    META_ECONOMIA = 0.20
    meta = float_salario * META_ECONOMIA

    totaldespesas = float_geral
    salariorestante = float_salario - totaldespesas

    if salariorestante >= meta:
        print(f'Olá, {nome}')
        print(f'Seu salário restante é {salariorestante:.2f}.')
        print(f'A meta desse mês era {meta:.2f}.')
        print('META DE 20% ATINGIDA!!!')

    elif salariorestante == 0:
        print(f'Olá, {nome}')
        print(f'Seu salário restante é {salariorestante:.2f}.')
        print(f'A meta desse mês era {meta:.2f}.')
        print(f'Seu orçamento chegou ao limite esse mês.')

    elif salariorestante < 0:
        print(f'Olá, {nome}')
        print(f'Seu salário restante é {salariorestante:.2f}.')
        print(f'A meta desse mês era {meta:.2f}.') 
        print(f'Seu salário é negativo, você não pode guardar nada.')

    
    else:
        print(f'Olá, {nome}')
        print(f'Seu salário restante é {salariorestante:.2f}.')
        print(f'A meta desse mês era {meta:.2f}.')
        print(f'Você infelizmente não atingiu a meta.')

except ValueError:
    print('Digite um número válido.')