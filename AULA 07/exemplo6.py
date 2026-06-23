estoque = ["Notebook", "Teclado", "Monitor"]
#pop() — Remover por posição e guardar o valor:
removido = estoque.pop(0)
print(removido) 
print(estoque) 

#in — Verificar se existe:

print("Teclado" in estoque) 
print("Mouse" in estoque) 
if "Teclado" in estoque:
    estoque.remove("Teclado")