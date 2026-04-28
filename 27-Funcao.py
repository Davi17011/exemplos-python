import os
os.system("cls")
#Criando a primeira funcao
def escreva():
    print("Olá Mundo")

#Criando uma funcao com parametro
def exibir_dados(nome,idade,email):
    print(f"Nome: {nome}")
    print(f"Idade {idade}")
    print(f"Email {email}")
    print("=" * 100)

#Chamando a funcao
escreva()

#Chamando a funcao exibir_dados
exibir_dados("Davi",16,"davi@gmail.com")