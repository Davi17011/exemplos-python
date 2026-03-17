import os
os.system("cls")

placa_do_carro = input("digite a placa do carro:")
velocidade = float(input("digite a velocidade:"))

if velocidade >= 80:
    print("voce esta acima do limite permitido, você esta multado")

elif velocidade <= 79:
    print("voce esta dentro do limite permitido")
