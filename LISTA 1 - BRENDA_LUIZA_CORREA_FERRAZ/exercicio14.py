#Brenda Luiza Correa Ferraz - Exercício 14

valor_compra = float(input("Digite o valor de compra do produto: R$ "))
 
if valor_compra < 20.00:
    valor_venda = valor_compra * 1.45
else:
    valor_venda = valor_compra * 1.30
 
print(f"O valor de venda deve ser: R$ {valor_venda:.2f}")
