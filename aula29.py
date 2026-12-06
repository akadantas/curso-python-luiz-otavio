"""
Introdução ao try/except
try -> tentar executar o código
except -> ocorreu algum erro ao tentar executar
"""

numero_str = input('Vou dobrar o seu número: ')

try:
    numero_float = float(numero_str)
    print(f'Você digitou {numero_float}.')
    print(f'O dobro de {numero_str} é {numero_float * 2}.')
except:
    print('Isso não é um ')