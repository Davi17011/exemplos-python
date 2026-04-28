import os 
os.system("cls")
def conta(valor, pessoas):
    return valor / pessoas

print("Seja bem vindo ao App Minha Conta!")   
valor = float(input("Informe o valor da conta: "))
pessoas = int(input("Digite o número de pessoas: "))

input("Pressione Enter para calcular...")


print("\nTotal da conta: R$", valor)
print("Número de pessoas:", pessoas)
print("Valor por pessoa: R$", conta(valor, pessoas))
