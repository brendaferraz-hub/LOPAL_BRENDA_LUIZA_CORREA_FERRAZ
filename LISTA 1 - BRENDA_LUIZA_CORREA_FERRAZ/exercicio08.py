#Brenda Luiza Correa Ferraz - Exercício 08

salario_bruto = float(input("Digite o salário bruto: R$ "))
valor_prestacao = float(input("Digite o valor da prestação: R$ "))
 
limite = salario_bruto * 0.30
# 0.30 porque é uma porcentagem de taxa
 
if valor_prestacao <= limite:
    print("Empréstimo concecido.")
else:
    print("Empréstimo NÃO pode ser concedido (excede 30% do salário).")
