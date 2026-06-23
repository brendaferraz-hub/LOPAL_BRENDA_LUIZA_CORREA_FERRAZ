#Brenda Luiza Corrêa Ferraz - exercício 12

precos = {"Arroz": 6.50, "Feijão": 8.20, "Óleo": 9.90, "Macarrão": 4.30}

print("Preços antes do reajuste:", precos)

for produto in precos:
    precos[produto] = round(precos[produto] * 1.10, 2)

print("Preços depois do reajuste:", precos)