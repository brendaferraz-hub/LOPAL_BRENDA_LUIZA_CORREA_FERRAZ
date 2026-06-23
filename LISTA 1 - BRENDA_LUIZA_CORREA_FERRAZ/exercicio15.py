#Brenda Luiza Correa Ferraz - Exercício 15

temp = float(input("Digite a temperatura atual: "))

if temp <= 15: 
     print("Muito frio") 
elif 16 <= temp <= 23: 
    print("Frio") 
elif 23 < temp <= 26: 
    print("Agradável") 
elif 26 < temp <= 30: 
    print("Calor") 
else:
     print ("Muito quente")
