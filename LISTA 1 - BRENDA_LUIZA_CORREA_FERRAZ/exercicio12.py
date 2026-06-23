#Brenda Luiza Correa Ferraz - Exercício 12

a = int(input("Digite o valor de A: "))
b = int(input("Digite o valor de B: "))
 
if a > b:
    aux = a
    a = b
    b = aux
 
print(f"Valores em ordem crescente: A = {a}, B = {b}")
