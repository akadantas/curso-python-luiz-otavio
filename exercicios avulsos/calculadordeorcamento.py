#Calculadora de orçamento simples
import os

titulo='CALCULADORA DE ORÇAMENTO'
repeat1=3*'='
repeat2=32*'='

print(repeat1, titulo , repeat1)
print(repeat2)

orcamento=float(input('Digite seu orçamento em reais. R$ '))
gasto=float(input('Digite o quanto você quer gastar ou o valor da sua compra. R$ '))

os.system("cls" if os.name == "nt" else "clear")

calculogasto=orcamento-gasto

print(repeat2)

print("Você tinha R$",orcamento)
print("Você gastou R$",gasto)
print(f"Você fez uma compra de R${gasto} e sobrou R${calculogasto:.2f}")

print(repeat2)

