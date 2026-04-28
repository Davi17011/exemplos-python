import os 
os.system("cls")

def somar(numero1, numero2):
    resultado = numero1 + numero2
    return resultado

def subtrair(numero1, numero2):
    resultado = numero1 - numero2
    return resultado

def multiplicar(numero1, numero2):
    resultado = numero1 * numero2
    return resultado
    
def dividir(numero1, numero2):
    resultado = numero1 / numero2
    return resultado

def encerrar_programa():
    print("Você é burro não existe essa Operação!")
    input("Pressione Enter para finalizar ...")
    exit()


print("Seja bem vindo a super calculadora 2.0 pro max")

numero1 = int(input("Informe o primeiro número:"))
numero2 = int(input("Informe o segundo número:"))

print("Escolha uma das opções abaixo:")
print("[1] - Somar")
print("[2] - subtrair")
print("[3] - Multiplicar")
print("[4] - Dividir")

opcao = int(input("Escolha uma opção"))

if(opcao == 1):
    #Chamar a função Somar
    print(f"A soma é: {somar(numero1,numero2)}")

elif(opcao == 2):
    #Chamar a função Subtrair
    print(f"A subtração é:{subtrair(numero1,numero2)}")

elif(opcao == 3):
    #Chamar a função multiplicar
    print(f"A multiplicação é:{multiplicar(numero1,numero2)}")

elif(opcao == 4):
    #Chamar a função Dividir
    print(f"A divisão é:{dividir(numero1,numero2)}")

else:
    #Chamr a função encerrar
    encerrar_programa()

