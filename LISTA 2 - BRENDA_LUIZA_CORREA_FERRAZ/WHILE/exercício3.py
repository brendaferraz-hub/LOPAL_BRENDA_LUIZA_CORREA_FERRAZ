# Brenda Luiza Correa Ferraz - Exercício 3

menosQue21 = 0
maisQue50 = 0

while True:

    idade = int(input("Digite sua idade:"))

    if idade == -99:
        break

    if idade < 21:
        menosQue21 += 1
    elif idade > 50:
        maisQue50 += 1

print("Quantidade de pessoa com menos de 21 anos:", menosQue21)
print ("Quantidade de pessoa com mais que 50 anos:", maisQue50)
