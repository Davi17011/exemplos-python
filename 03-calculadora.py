import os 
os.system("cls")

# 1 Etapa - Entrada - Dados
numero01 = float(input("Digite um número:"))
numero02 = float(input("Digite um segundo número:"))

operacao = input("Esclha a operção:")

#SE
if(operacao == "+"):
    resultado = numero01 + numero02
elif(operacao == "-"):
    resultado = numero01 - numero02
elif(operacao == "*"):
    resultado = numero01 * numero02
elif(operacao == "/"):
    resultado = numero01 / numero02

print("O resultado é: ", resultado)


