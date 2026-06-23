# Brenda Luiza Correa Ferraz - Exercício 4

soma_pares = 0
soma_impares = 0

numero = int(input("Digite um número: "))

while numero <= 1000:
    if numero % 2 == 0:
        soma_pares += numero
    else:
        soma_impares += numero

    numero = int(input("Digite outro número: "))

print("Soma dos pares:", soma_pares)
print("Soma dos ímpares:", soma_impares)