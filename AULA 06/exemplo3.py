
estoque = ["Notebook", "Teclado", "Monitor"]

#pop() — Remover por posição e guardar o valor:
valor_removido = estoque.pop(0)

print(estoque) 
print(valor_removido) 

numero_indice = 1
estoque.pop (numero_indice)
print (estoque)
 
# Verificar valor no array com "IF"
if "Teclado" in estoque:
    print("Teclado está disponivel no estoque")
else:
    print("Teclado não está mais disponível no estoque")


# Verificar valor no array com "IN"
print ("Teclado" in estoque)   
print("Mouse" in estoque)

