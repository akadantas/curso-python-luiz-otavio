#exercicio sobre um programa de controle financeiro controle financeiro

import os

LIMPAR_TERMINAL = os.system('cls' if os.name == 'nt' else 'clear')

nome = input('Digite o seu nome: ')
salario_mensal = float(input('Digite seu salário mensal R$'))
aluguel = float(input('Digite o valor do seu aluguel R$'))
alimento = float(input('Digite o valor que você gasta com alimentos por mês R$'))
contas = float(input('Digite o valor das suas despesas gerais \
água, luz, gás e etc em R$'))
lazer = float(input('Digite o valor que você gasta com lazer: '))

META_ECONOMIA = salario_mensal * 0.20
totaldespesas = (aluguel + alimento + contas + contas + lazer)
salariodespesa = salario_mensal - totaldespesas

try:

