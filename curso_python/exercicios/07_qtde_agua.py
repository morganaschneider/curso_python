# Faça um programa que vende uma garrafa de água:
# Se o cliente escolher água mineral natural, será cobrado R$1,50
# Se o cliente escolher água mineral com gás, será cobrado R$2,50

texto = """
Escolha a sua água para comprar
(1) Água mineral natural
(2) Água mineral com gás
"""
opcao = input(texto)

# Inicializa a variável que vai guardar o preço da água
conta = 0 

# Verifica qual opção o usuário escolheu e define o preço
if opcao == "1":
    conta = 1.5
    
elif opcao == "2":
    conta = 2.5
    
else:
    print("Entre com a porra da opção correta, por favor.")

if conta != 0:
    print(f"Preço da garrafa: R$ {conta:.2f}")
    
    quantidade = int(input("Quantas garrafas você deseja comprar? "))
    # Calcula o total a pagar
    total = conta * quantidade

    # Mostra o resultado formatado em duas casas decimais
    print(f"Total a pagar: R$ {total:.2f}") 


