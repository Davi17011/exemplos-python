import os
os.system("cls")

quilometros = float(input("Digite quantos quilometros foi percorrido:"))
litros = float(input("Digite quantos litros de combustivel foi gasto:"))

consumo_medio = quilometros / litros
print(f"O consumo de combustivel foi: {consumo_medio} km/l")