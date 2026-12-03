#exercicio sobre reserva de hotel para estudar tudo q eu já sei

nome=input('Digite o seu nome: ')
idade=int(input('Digite a sua idade: '))
fidelidade= 'N'
autoriza= 'N'
valornoite = int(120)
cafedamanha = int(30)
subtotal = (nt * valornoite) + (cf * cafedamanha)
desconto = subtotal * 0.10

#continuidade caso seja maior
if idade < 18:
    print('Você é menor de idade.')
    autoriza=input('Você possui autorização? S/N').upper()

if idade >= 18 or autoriza == 'S':
    nt=int(input('Quantas noites você pretende ficar?: '))
    cf=input('Você deseja café da manha? S/N: ').upper()
    fidelidade=input('Você tem cadastro de fidelidade? S/N: ').upper()
    
    if nt <= 0:
        print('Quantidade invalidas de noites')

    else:
        valortotal= nt * valornoite
        if cf == 'S':
            valor_cafe = nt * cafedamanha

        else:
            valor_cafe = 0

        subtotal = valortotal + valor_cafe

    if nt >= 5 or fidelidade == 'S':
        total = subtotal - desconto

    else:
        print('========= RESULTADO =========')
    print(f'Nome: {nome}')
    print(f'Quantidade de noites: {nt}')
    print(f'Valor das diárias: R${valornoite:.2f}')
    print(f'Valor do café da manha: R${cafedamanha:.2f}')
    print(f'Subtotal: R${subtotal:.2f}')
    print(f'Valor do desconto: R${desconto:.2f}')
    print(f'Total da Hospedagem: R${total:.2f}')
        

else:
    print('Reserva de quarto negada.')
            


    


