estoque = ["notebook", "mouse", "teclado"]


# adicionando valores (append)
valor_novo = "webcam"
print(estoque)
print(estoque[-1])
estoque.append("monitor")
print(estoque)
print(estoque[-1])
estoque.append(valor_novo)
print(estoque)


# excluindo valores PELO VALOR (remove)
estoque.remove("mouse")
print(estoque)
print(estoque[2])

daniel_bravo = "webcam"
estoque.remove(daniel_bravo)
print(estoque)

# excluir valores pelo ÍNDICE (pop)
valor_excluido = estoque.pop(0)
print(estoque)
print(valor_excluido)

numero_indice = 1
estoque.pop(numero_indice)
print(estoque)


# in = Verificar se tem o valor no array

print("teclado" in estoque)
print("notebook" in estoque)



if "teclado" in estoque:
    print("Opa, tem teclado sim!")
else:
    print("Não tem mais")

estoque.remove("teclado")




lista_compras = []
print(lista_compras)