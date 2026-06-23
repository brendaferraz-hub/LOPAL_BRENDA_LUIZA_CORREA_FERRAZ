import math

valor1 = float (input("Valor da sua hora de trabalho: "))
valor2 = float (input("Quantas horas o projeto vai durar: "))

precoBase = valor1 * valor2
precoFinal = math.ceil(precoBase * 7.5)  

if precoBase < 1000:
    print ("Projeto de baixo")
elif precoBase >1000 and precoBase <5000:
    print ("Projeto de médio custo")
else: 
    print ("Projeto Premium")
print (f"O valor cobrado é: {precoFinal}")
