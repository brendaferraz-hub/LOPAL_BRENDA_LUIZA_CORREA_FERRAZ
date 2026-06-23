# Brenda Luiza Correa Ferraz - Exercício 01

soma = 0
contador = 0

while True:

    numero = float(input("Digite um número: "))

    if numero <0:
        break 

    soma += numero
    contador += 1

if contador >0:
    media = soma / contador
    print("Soma:", soma)
    print ("Média:", media) 
else:
    print("Nenhum numero válido foi digitado")