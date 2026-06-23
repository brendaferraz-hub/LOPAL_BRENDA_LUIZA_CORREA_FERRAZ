#Brenda Luiza Correa Ferraz - Exercício 06

a = int(input("Digite o valor de a: "))
b = int(input("Digite o valor de b: "))
 
if b == 0:
    print("Erro: Não é possível dividir por zero.")
elif a % b == 0:
    print(f"{a} é divisível por {b}")
else:
    print(f"{a} não é divisível por {b}")
