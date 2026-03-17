 
import os
 
os.system("cls")
 
#1 passo - Variaveis e entradas
print("Seja bem vindo ao Boletim Virtual")
 
nota01 = float(input("Digite a primeira nota:"))
nota02 = float(input("Digite a segunda nota:"))
nota03 = float(input("Digite a terceira nota:"))
 
media = (nota01 + nota02 + nota03) / 3
 
print("Sua média é: ", media)
 
if(media>=7):
    print("Você foi Aprovado")
   
elif(media>=4 and media <=6):
    print("Você está de recuperação")
 
else:
    print("Você foi reprovado")