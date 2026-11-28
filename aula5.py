#bool -> apresenta apenas true e false, ambos com letra maiuscula
#exemplo de uso

#significa que se 10 for = a 10 -> True se nao False

#exemplo de uso com if e else e input
r=input("Qual o seu numero?")

if not r.isdigit():
    print("digite um numero valido")

else:
    r=int(r)
    if r==10:
        print("numero é igual a dez")
    else:
        print("seu numero nao é dez")