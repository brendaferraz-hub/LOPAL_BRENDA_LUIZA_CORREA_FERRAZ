#Brenda Luiza Correa Ferraz - Exercício 07

horas_trabalho = float(input("Informe o total de horas trabalhadas: "))
salario_bruto = horas_trabalho * 19.50
 
if salario_bruto > 1500:
    imposto = salario_bruto * 0.10
    salario_liquido = salario_bruto - imposto
else:
    salario_liquido = salario_bruto
 
print(f"Salário Bruto: R$ {salario_bruto:.2f}")
print(f"Salário Líquido: R$ {salario_liquido:.2f}")

