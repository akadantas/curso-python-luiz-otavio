#exercicios while aninhados

letras = 0
grupo = 1
numero = 1


while grupo <= 3:
    numero = 1
    letras += 1

    if letras == 1:
        print('A')
    elif letras == 2:
        print('B')
    else:
        print('C')

    while numero <= 3:
        print(numero)
        numero += 1
        
    grupo += 1

