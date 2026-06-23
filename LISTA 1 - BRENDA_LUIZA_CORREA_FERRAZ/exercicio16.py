#Brenda Luiza Correa Ferraz - Exercício 16

idade = int(input ("Digite sua idade: "))

if idade < 2: 
    print ("classificacao = Bebê")
elif idade <= 12:  
    print ("classificacao = Criança") 
elif idade < 23:
    print ("classificacao = Adolescente")
elif idade < 70:
    print ("classificacao = Adulto")
elif idade > 70:
    print ("classificacao: idoso")
