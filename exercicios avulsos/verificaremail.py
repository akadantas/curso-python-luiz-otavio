#exercecio sobre in not in

nome=input('Digite seu nome: ')
email=input('Digite seu email: ')


if '@' in email and '.' in email and ' ' not in email:
    print(f'Olá, {nome}.  ')
    print(f'Seu email {email} é valido')



else:
    print('===== RESULTADO =====')
    print(f'Olá, {nome}')
    print('Seu email não é valido. Tente novamente.')
    print('=====================')