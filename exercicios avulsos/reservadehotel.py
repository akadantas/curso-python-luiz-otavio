
# Exercício sobre reserva de hotel

nome = input('Digite o seu nome: ')
idade = int(input('Digite a sua idade: '))
fidelidade = 'N'
autoriza = 'N'

valornoite = 120
cafedamanha = 30

# Verificação de idade
if idade < 18:
    print('Você é menor de idade.')
    autoriza = input('Você possui autorização? S/N: ').upper()

if idade >= 18 or autoriza == 'S':
    nt = int(input('Quantas noites você pretende ficar?: '))
    cf = input('Você deseja café da manhã? S/N: ').upper()
    fidelidade = input('Você tem cadastro de fidelidade? S/N: ').upper()

    if nt <= 0:
        print('Quantidade inválida de noites')

    elif cf != 'S' and cf != 'N':
        print('Resposta inválida para café da manhã.')

    elif fidelidade != 'S' and fidelidade != 'N':
        print('Resposta inválida para fidelidade.')

    else:
        # Cálculo das diárias
        valor_diarias = nt * valornoite

        # Cálculo do café
        if cf == 'S':
            valor_cafe = nt * cafedamanha
        else:
            valor_cafe = 0

        # Subtotal
        subtotal = valor_diarias + valor_cafe

        # Desconto
        if nt >= 5 or fidelidade == 'S':
            desconto = subtotal * 0.10
        else:
            desconto = 0

        # Total
        total = subtotal - desconto

        # Resultado
        print('\n========= RESULTADO =========')
        print(f'Nome: {nome}')
        print(f'Quantidade de noites: {nt}')
        print(f'Valor das diárias: R$ {valor_diarias:.2f}')
        print(f'Valor do café da manhã: R$ {valor_cafe:.2f}')
        print(f'Subtotal: R$ {subtotal:.2f}')
        print(f'Valor do desconto: R$ {desconto:.2f}')
        print(f'Total da hospedagem: R$ {total:.2f}')

else:
    print('Reserva de quarto negada.')

            


    


