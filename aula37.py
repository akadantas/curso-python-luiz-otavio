"""
Repetições
while (enquanto)
Executa uma ação enquanto uma condição for verdadeira
Loop infinito -> Quando um código não tem fim
"""
# contador = 0

# while contador <= 100:
#     contador += 1

#     if contador == 6:
#         print('Não vou mostrar o 6.')
#         continue

#     if contador >= 10 and contador <= 27:
#         print('Não vou mostrar o', contador)
#         continue

#     print(contador)

#     if contador == 40:
#         break


# print('Acabou')



#exercicio avulso de caixa eletronico com saque limitado com continue

#bibliotecas
import os

#variaveis
saldo = 1000
contador = 5

#loop
while contador >= 1:

    saque = int(input('Digite o valor do seu saque: R$'))
    contador -= 1
    os.system("cls" if os.name == "nt" else "clear")

    if saque > saldo:
        print('Você não pode ficar com o saldo negativo.')

    elif saque <= 0:
        print('Não é possivel sacar esse valor.')
        continue

    elif saque > 1000:
        print('Seu saque ultrapassou o seu saldo.')
        continue

    else:
        print('SAQUE APROVADO!!!')
        saldo -= saque
        print(f'Saque de R${saque} efetuado com sucesso!!!')
        print(f'Saldo atual: R${saldo}')


print('LIMITE DE CINCO TENTATIVAS EXCEDIDO!!!')
