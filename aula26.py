#aula um pouco mais aprofundada em f strings

"""
Formatação básica de strings
s - string
d - int
f - float
.<número de dígitos>f
x ou X - Hexadecimal
(Caractere)(><^)(quantidade)
> - Esquerda
< - Direita
^ - Centro
= - Força o número a aparecer antes dos zeros
Sinal - + ou -
Ex.: 0>-100,.1f
Conversion flags - !r !s !a 
"""

variavel = 'JOSÉ'
print(f'{variavel: >10}.') #10 espaços a frente
print(f'{variavel:1>10}.') #10 numeros 1 antes de escrever JOSÉ
print(f'{variavel:^10}.')  #centraliza JOSÉ no meio
print(f'{10288.3444949:0>+10,.1f}')#nao faço ideia kkkkkkkk nao é importa (naot tanto)
print(f'O hexadecimal de 5056 é {5056:08x}.')