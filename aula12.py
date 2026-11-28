import os
nome=input('Digite seu nome: ')
idade=int(input('Digite sua idade: '))
altura=float(input('Digite sua altura em cm: '))
peso=float(input('Digite seu peso: '))
altura_m=altura/100
imc=peso/(altura_m**2)

os.system("cls" if os.name == "nt" else "clear")

print(f"Olá, {nome}, você tem {idade} anos.\nVocê tem {altura} cm de altura e {peso}Kg.")
print(f"Seu IMC é: {imc:.2f}")

#remake da aula passada com o uso de Fstrings