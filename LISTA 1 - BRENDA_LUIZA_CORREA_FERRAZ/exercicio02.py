#Brenda Luiza Correa Ferraz - Exercício 02

import math

num = float(input("Digite um número: "))

if num >= 0:
    raiz = math.sqrt(num)
    print(f"O número é positivo. A raiz quadrada é: {raiz:.2f}")
else:
    # se for negativo eleva ao quadrado
    quadrado = num ** 2
    # numero 2 significa "elevado ao quadrado"
    print("O número é negativo. O quadrado dele é:", quadrado)