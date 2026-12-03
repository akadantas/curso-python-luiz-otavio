#exercicio sobre reserva de hotel para estudar tudo q eu já sei

nome=input('Digite o seu nome: ')
idade=int(input('Digite a sua idade: '))
fidelidade= 'N'
#continuidade caso seja maior

if idade >= 18:
    nt=int(input('Quantas noites você pretende ficar?: '))
    cf=input('Você deseja café da manha? S/N: ').upper()
    fidelidade=input('Você tem cadastro de fidelidade? S/N: ').upper()

    if nt < 0:
        print('Quantidade invalidas de noites')

    elif idade < 18:
        print('Você é menor de idade.')
        


