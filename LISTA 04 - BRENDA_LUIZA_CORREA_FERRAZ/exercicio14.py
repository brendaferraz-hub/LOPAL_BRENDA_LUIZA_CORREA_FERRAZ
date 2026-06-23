#Brenda Luiza Corrêa Ferraz - exercício 14

catalogo = {"Notebook": 3500.00, "Mouse": 89.90, "Teclado": 129.00}

while True:
    print("\nMENU")
    print("1 - Consultar preço de um produto")
    print("2 - Adicionar produto")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        prod_busca = input("Qual produto deseja consultar? ")
        if prod_busca in catalogo:
            print(f"Preço de {prod_busca}: R$ {catalogo[prod_busca]:.2f}")
        else:
            print("Produto não encontrado no catálogo.")

    elif opcao == "2":
        novo_prod = input("Nome do novo produto: ")
        novo_preco = float(input(f"Preço de {novo_prod}: R$ "))
        catalogo[novo_prod] = novo_preco
        print(f"'{novo_prod}' adicionado com sucesso!")

    elif opcao == "0":
        print("Saindo do sistema... Até logo!")
        break
    else:
        print("Opção inválida! Tente novamente.")