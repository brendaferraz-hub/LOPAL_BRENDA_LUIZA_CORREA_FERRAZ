#Brenda Luiza Correa Ferraz - Exercício 03

#calcular e armazenar salário com reajuste junto com o nome do funcionário

def calcular_reajuste(lista_salarios):
    novos_salarios = []
    for salario in lista_salarios:
   
        novos_salarios.append(salario * 1.08)
    return novos_salarios
 
nomes = []
salarios = []
 
print("Cadastro de 20 pessoas (Nome e Salário):")
for i in range(20):
    nome = input(f"Nome da {i+1}ª pessoa: ")
    salario = float(input(f"Salário de {nome}: R$ "))
    nomes.append(nome)
    salarios.append(salario)
 
novos_salarios = calcular_reajuste(salarios)
 
print("\nListagem com Reajuste de 8%")
for i in range(20):
    print(f"{i+1}. Nome: {nomes[i]} | Novo Salário: R$ {novos_salarios[i]:.2f}")

