#Brenda Luiza Correa Ferraz - Exercício 13

n1 = float(input("Nota 1:"))
n2 = float(input("Nota 2:"))
n3 = float(input("Nota 3:"))
faltas = int(input("Número de faltas:"))
 
media = (n1 + n2 + n3) / 3
limite_faltas = 80 * 0.25 
# 25% de 80 aulas = 20 faltas
 
if faltas > limite_faltas:
    print(f"Situação: Reprovado por Falta (Faltas: {faltas})")
elif media < 7.0:
    print(f"Situação: Reprovado por Média (Média: {media:.1f})")
else:
    print(f"Situação: Aprovado (Média: {media:.1f})")
