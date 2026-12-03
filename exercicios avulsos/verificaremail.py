#exercecio sobre in not in

nome=input('Digite seu nome: ')
email=input('Digite seu email: ')


if '@' in email and '.' in email and ' ' not in email:
    print('===== RESULTADO =====')
    print(f'Olá, {nome}.  ')
    print(f'Seu email {email} é valido')
    print('=====================')


else:
    print('===== RESULTADO =====')
    print(f'Olá, {nome}.')
    print(f'Seu email {email} não é valido. Tente novamente.')
    print('=====================')