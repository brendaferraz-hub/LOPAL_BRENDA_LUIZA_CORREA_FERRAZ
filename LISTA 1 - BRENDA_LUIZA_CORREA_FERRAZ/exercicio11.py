#Brenda Luiza Correa Ferraz - Exercício 11

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
media = (nota1 + nota2) / 2
 
print(f"Média: media:.1f")
#.1f para retornar somente uma casa decimal 

if media >= 7.0:
    print("Situação: aprovado!!")
elif media < 3.0:
    print("Situação: reprovado")
else:
    print("Situação: recuperação")
