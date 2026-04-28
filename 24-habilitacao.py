import os 
os.system("cls")

print("Exemplo Habilitação com while")

resposta = "sim"

while(resposta == "sim"):

    nome = input("Digite seu nome: ")
    idade = int(input("Digite sua idade:"))

    if(idade >=18):
        habilitacao = int(input("Possui Habilitação? (1 - Sim ou 2 - Não):"))

        if (habilitacao ==1):
            print("Você pode dirigir!")

        else:
            print("Você não possui Habilitação")

    else:
        print("Você é menor de idade!")

    resposta = input("Você gostaria de executar novamente? (3 - sim ou 4 - não)")

print("Fim do programa, espero ter ajudado!")