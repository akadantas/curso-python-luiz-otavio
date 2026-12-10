#exercicio de verificação se a missa foi concluida com flags is is not e none

missao_concluida = False
recompensa = None

conc = input('Você concluiu a missão? S/N').upper()
if conc is 'S':
    missao_concluida = True
    recompensa = input('Digite o nome da recompensa: ')
    
elif conc is not 'S':
    missao_concluida = False
    recompensa = None

print(f'A missão foi concluida?: {missao_concluida}')
print(f'A recompensa: {recompensa}')



