#Brenda Luiza Correa Ferraz - Exercício 01

#preencher um vetor com os numeros pares do número 2 a 20.

def preencher_pares():
    vetor = []

    for numero in range (2,21,2):
        vetor.append(numero)

    return vetor

pares = preencher_pares()

print ("Números pares de 2 a 20:")
print (pares)