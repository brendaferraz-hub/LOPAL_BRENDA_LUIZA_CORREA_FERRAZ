#Brenda Luiza Correa Ferraz - Exercício 10

a = float(input("Lado A: "))
b = float(input("Lado B: "))
c = float(input("Lado C: "))
 
if a < b + c and b < a + c and c < a + b:
    if a == b == c:
        print("Triângulo Equilátero")
    elif a == b or a == c or b == c:
        print("Triângulo Isósceles")
    else:
        print("Triângulo Escaleno")
else:
    print("Os valores informados não podem formar um triângulo.")
