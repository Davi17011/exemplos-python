import os
os.system("cls")

print("Atividade - IMC")

peso = float(input("Informe seu peso: "))
altura = float(input("Informe sua altura: "))

# Calculando o imc
imc = peso / (altura * altura)

if(imc < 16.9):
    print("Muito abaixo do peso")
elif(imc >= 17 and imc <= 18.4):
    print("Abaixo do Peso")
elif(imc >= 18.5 and imc <= 24.9):
    print("Peso Normal")
elif(imc >= 25 and imc <= 29.9):
    print("Acima do Peso")
elif(imc >= 30 and imc <= 34.9):
    print("Obesidade Grau I")
elif(imc >= 35 and imc <= 40):
    print("Obesidade Grau II")
else:
    print("Obesidade Grau III")

print(f"Seu IMC é: {imc}")