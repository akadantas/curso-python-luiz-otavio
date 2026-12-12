#exercicio caixa eletronico

saldo = 500
sacar = True

while sacar == True:

    try:
        menu = int(input(f'{'='*10}MENU{10*'='} \n' \
    'Consultar saldo: 1 \n' \
    'Sacar Dinheiro: 2 \n' \
    'Sair: 3 \n' \
    'R: '))

        if menu == 3:
            sacar == False

        


    except ValueError:
        pass