"""
Fatiamento de strings
 012345678
 Olá mundo
-987654321
Fatiamento [i:f:p] [::]
Obs.: a função len retorna a qtd 
de caracteres da str
"""

variavel = "Olá mundo"
print(variavel[4:])
print(variavel[4:7]) #para no 7 ou seja nao digita o 7
print(len(variavel)) # len diz quantos caracteres tem dentro da variavel obs: espaços tambem sao caracteres
#indice começa de 0
#contagem do len começa do 1

print(variavel[0:len(variavel):1])
print(variavel[0:len(variavel):2])
print(variavel[0::1])
print(variavel[0:9:1])
print(variavel[-1:-10:-1])