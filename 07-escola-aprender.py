import os 
os.system("CLS")

print("Olá você é muito bem vindo aqui, prazer meu nome é DAVI")

nivel = int(input("Digite o nível do professor (1, 2 ou 3): "))
aulas = int(input("Digite a quantidade de aulas por semana: "))

if nivel == 1:
    valor_hora = 12
elif nivel == 2:
    valor_hora = 17
elif nivel == 3:
    valor_hora = 25
else:
    print("Nível inválido!")
    exit()

salario_semanal = aulas * valor_hora
salario_mensal = salario_semanal * 4

print("Salário semanal: R$", salario_semanal)
print("Salário mensal: R$", salario_mensal)