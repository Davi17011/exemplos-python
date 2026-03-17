import os 
os.system("CLS")

# Recebe um número do usuário
numero=int(input ("Digite um numero: "))

# Verifica se é par ou ímpar
if(numero % 2 == 0):
    print("O numero é par")

else:
    print("O numero é impar")