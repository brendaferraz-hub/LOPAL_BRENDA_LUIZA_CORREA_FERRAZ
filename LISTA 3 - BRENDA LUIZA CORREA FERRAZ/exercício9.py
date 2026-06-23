#Brenda Luiza Correa Ferraz - Exercício 09

temperaturas_c = []
print("Digite as temperaturas (ou 'sair' para parar):")

while True:
    entrada = input("Temperatura C: ")
    
    if entrada == "sair" or entrada == "SAIR" or entrada == "Sair":
        break
        
    temperaturas_c.append(float(entrada))

print("")
print("Tabela de Conversão")
for c in temperaturas_c:
    f = (c * 1.8) + 32
    print(c, "graus Celsius equivale a", f, "Fahrenheit")