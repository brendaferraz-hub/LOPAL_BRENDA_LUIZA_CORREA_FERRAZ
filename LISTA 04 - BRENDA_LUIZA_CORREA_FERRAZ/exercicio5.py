#Brenda Luiza Corrêa Ferraz - exercício 5

estoque = {"Mouse": 89.90, "Teclado": 129.00, "Monitor": 899.00}

busca_produto = input("Digite o nome do produto para buscar no estoque: ")

if busca_produto in estoque:
    print(f"O preço do produto é R$ {estoque[busca_produto]:.2f}")
else:
    print("Produto não encontrado.")