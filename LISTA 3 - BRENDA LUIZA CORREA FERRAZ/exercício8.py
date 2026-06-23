#Brenda Luiza Correa Ferraz - Exercício 08


def produto_mais_caro(lista_produtos, lista_precos):
    if len(lista_precos) == 0:
        return "Nenhum produto cadastrado."
        
    maior_preco = max(lista_precos)
    indice = lista_precos.index(maior_preco)
    return lista_produtos[indice]

produtos = []
precos = []

print("Cadastro de Produtos (Digite 'SAIR' para terminar):")
while True:
    nome = input("Nome do produto: ")
    if nome == "SAIR" or nome == "sair":
        break
    preco = float(input("Preço: "))
    
    produtos.append(nome)
    precos.append(preco)

vencedor = produto_mais_caro(produtos, precos)
print("O produto mais caro é:", vencedor)