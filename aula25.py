#aula sobre interpolação basica de strings

"""
Interpolação básica de strings
s - string
d e i - int
f - float
x e X - Hexadecimal (ABCDEF0123456789)
"""

nome= 'José'
preco=129.45
variavel= '%s, o preço é R$%.2f' % (nome, preco)
print(variavel)
print('O hexadecimal de %d é %04x.' % (33836272, 33836272))
print('O hexadecimal de %d é %04X.' % (33836272, 33836272))