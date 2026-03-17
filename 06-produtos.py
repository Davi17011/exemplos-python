import os 
os.system("CLS")

print("Olá você é muito bem vindo aqui, prazer meu nome é DAVI")

    # Receber entradas do usuário
produto = input("\nDite a descricao do produto: ")

quantidade = int(input("\nDigite a Quantidade adquirida: "))

preco_unitario = float(input("\nDigite o preco unitario: "))

# Calcular o total (sem desconto)

total = quantidade * preco_unitario

# Determinar a taxa de desconto com base na quantidade

if quantidade <=5:
    taxa_desconto = 0.02

elif(quantidade >=5 and quantidade <10):
    taxa_desconto = 0.03

else:
    taxa_desconto = 0.05

# Calcular o valor do desconto
valor_desconto = total - taxa_desconto

print("\nO total sem desconto é: ", total)

print("\nO total com desconto é {valor_desconto:.2f} ", valor_desconto )


