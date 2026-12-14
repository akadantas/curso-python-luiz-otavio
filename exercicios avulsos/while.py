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

print(f'TABUADA DO {tabuada1}')

while contador2 <= 5:
    contador1 = 1
    if contador2 >= 5:
        pass
    print(f'{tabuada2} x {contador2} = {tabuada2 * contador2}')
    contador2 += 1

   
    while contador1 <= 5:
        print(f'{tabuada1} x {contador1} = {tabuada1 * contador1}')  
        contador1 += 1

        

 


    
    
    

