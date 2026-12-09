#exercicio sobre um programa de assistencia tecnica

#Cadastro do cliente

nome=input('Digite o nome do seu cliente: ')
telefone=input('Digite o telefone do cliente: ')
dispositivo=input('Qual o tipo de aparelho do seu cliente?\n\
[1] Celular\n[2] Notebook\n[3] Tablet\n \
R: ')

#variaveis do dispositivo
celular='1'
notebook='2'
tablet='3'

#condicionais de cadastro

if dispositivo != '1' and dispositivo != '2' and dispositivo != '3':
        print('Dispositivo inválido!!!')
else:
    pass
        
if len(nome) >= 3:
    pass
else:
    print('Nome inválido. Digite um nome com no minimo 3 letras.')

if len(telefone) == 11 and telefone .isdigit():
    pass
else:
    print('Seu número é inválido. Digite um número com pelo menos 11 números.')

#idenficaçao e valores de serviço

if dispositivo == '1' or dispositivo == '2' or dispositivo == '3':
    disp = dispositivo

    if disp == '1':
        codigo = 'CEL'
        valor = float(80)

    elif disp == '2':
        codigo = 'NOT'
        valor = float(150)

    else:
        codigo = 'TAB'
        valor = float(110)

else:
    print('Você digitou um valor inválido.')

#ordem de serviço e oculto do telefone

ANO = '2026'
SEPARADOR = '-'
DIGITOS_ORDEM = 4

ordem=input('Digite o número da ordem de serviço (4 números): ')

if len(ordem) != DIGITOS_ORDEM or not ordem.isdigit():
    print('Sua ordem de serviço é invalida!')

else:
    ordem_serviço = codigo + SEPARADOR + ANO + SEPARADOR + ordem

telefone_oculto = telefone[:2] + '*****' + telefone[-4:]

#informaçoes do atendimento

try:
    garantia=input('O aparelho está na garantia? S/N: ').upper()
    urgente=input('O atendimento é com urgencia? S/N: ').upper()
    fidelizado=input('O client é fidelizado? S/N: ').upper()
    peças=input('Quantas peças serão utilizadas?: ')
    valor_peças=float(input('Qual o valor total das peças?: '))

except ValueError:
    print(f'ERRO: você digitou um número inválido.')

#financeiro

valor_mao_de_obra = valor
TAXA_DESCONTO = 0.10
TAXA_URGENCIA = 0.15
TAXA_CARTAO = 0.03

if garantia == 'S':
    valor_mao_de_obra = 0

    mao_de_obra = valor_mao_de_obra

if urgente == 'S':
    adicional_urgencia = valor_mao_de_obra * TAXA_URGENCIA
    mao_de_obra = valor_mao_de_obra + adicional_urgencia

valor_total = mao_de_obra + valor_peças

if valor_total >= 300 or fidelizado == 'S':
    valor_desconto = valor_total (TAXA_DESCONTO / 100)
    valor_final = valor_total - valor_desconto





