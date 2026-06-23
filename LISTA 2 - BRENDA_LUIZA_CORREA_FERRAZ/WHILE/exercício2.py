# Brenda Luiza Correa Ferraz - Exercício 2

numero = float(input("Digite um número: "))

if numero < 0:
    print("Nenhum número válido foi digitado.")
else:
    maior = numero
    menor = numero

    while numero >= 0:
        if numero > maior:
            maior = numero
        if numero < menor:
            menor = numero

        numero = float(input("Digite outro número: "))

    print("Maior número:", maior)
    print("Menor número:", menor)