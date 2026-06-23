produtos = ["Notebook", "Mouse", "Teclado", "Fone"]

print(produtos[2])

print(produtos)

produtos[1] = "microfone"

print(produtos)

tamanho = len(produtos)

# Aqui está mostrando 4
print("Quantidade de indices no array: ", tamanho)


# Aqui está mostrando a 3ª Posição
ultimo_valor = tamanho - 1
print(ultimo_valor)
print("Mostrar o valor da 3ª Posição: ", produtos[ultimo_valor])



print(produtos)

# Eu passo por cada produto dentro do array
for produto in produtos:
    print(produto)
    
    
# Eu passo por cada posição do indíce mostro ele e também o produto

for i in range(len(produtos)):
    print("Valor índice: ", i)
    print("Valor produto: ", produtos[i])

# Não é possível mostar um valor de índice que não existe
#print(produtos[10])