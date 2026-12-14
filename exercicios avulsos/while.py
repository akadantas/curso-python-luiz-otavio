#projeto tabuada com while aninhado

# contador = 0

# while contador <= 4:
#     contador += 1
#     print(contador)

# contador = 5

# while contador >= 1:
#     print(contador)
#     contador -= 1

# print('FIM')
   

contador1 = 1
contador2 = 1

tabuada1 = int(input('Digite o número da tabuada que você deseja ver: '))
tabuada2 = int(input('Digite o segundo número que você quer a tabuada: '))

qual_tabuada = 1  # Controla o while de fora (1ª ou 2ª tabuada)

while qual_tabuada <= 2:
    # Define qual número será usado na volta atual
    if qual_tabuada == 1:
        numero_atual = tabuada1
    else:
        numero_atual = tabuada2

    print(f'\nTABUADA DO {numero_atual}')

    multiplicador = 1  # Reinicia o contador para o while de dentro
    while multiplicador <= 5:
        print(f'{numero_atual} x {multiplicador} = {numero_atual * multiplicador}')
        multiplicador += 1

    qual_tabuada += 1

    
    
    

