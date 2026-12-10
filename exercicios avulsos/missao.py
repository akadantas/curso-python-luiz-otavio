#exercicio de verificação se a missa foi concluida com flags is is not e none

missao_concluida = False
recompensa = None

conc = input('Você concluiu a missão? S/N').upper()
if conc == 'S':
    missao_concluida = True
    recompensa = input('Digite o nome da recompensa: ')
    if recompensa is not None:
       print(f'A recompensa: {recompensa}') 
       print(f'A missão foi concluida?: {missao_concluida}')

else:
    missao_concluida = False
    recompensa = None






