#Brenda Luiza Corrêa Ferraz - exercício 10

estoque = {"Notebook": {"preco": 3500.00, "quantidade": 5}, "Mouse": {"preco": 89.90, "quantidade": 20},"Teclado": {"preco": 129.00, "quantidade": 15},}

valor_total_estoque = 0


for produto, dados in estoque.items():
    subtotal = dados["preco"] * dados["quantidade"]
    valor_total_estoque += subtotal
    print(f"{produto}: R$ {dados['preco']:.2f} x {dados['quantidade']} un = R$ {subtotal:.2f}")

print(f"\nValor total do estoque: R$ {valor_total_estoque:.2f}")
