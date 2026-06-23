# Array: colchetes ([])

produtos = ["Notebook", "Mouse", "Teclado", "Fone"]

print(produtos [2])

print (produtos)
# para loop usamos for 

#  para modoficar algum produto
produtos [1] = "Microfone" 
print(produtos)

#A função len() retorna quantos itens há na lista.
tamanho = len(produtos)
#Aqui esta mostrando a terceira posição
print("A quantidade de indices no array:", tamanho)

ultimo_valor = tamanho -1
print (ultimo_valor)
print ("Qual valor da terceira posição?", produtos [ultimo_valor])

#Forma 1 — Direto no item (mais simples):
for produto in produtos:
    print(produto) 

#Forma 2 — Com índice (quando precisa da posição):
for i in range(len(produtos)):
    print("Valor índice",i)
    print ("Valor produto:", produtos [i])

