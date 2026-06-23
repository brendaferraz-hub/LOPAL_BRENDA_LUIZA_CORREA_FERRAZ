#Brenda Luiza Correa Ferraz - Exercício 02

#verificar se é impar ou par

def verificar_par_impar(vetor):
    print("")
    print("Resultado Final")
    for num in vetor:
        if num % 2 == 0:
            resultado = "PAR"
        else:
            resultado = "ÍMPAR"
        print("O número", num, "é", resultado)

NUM = []
print("Preencha a lista com 15 valores:")

for i in range(15):
    num = int(input("Valor: "))
    NUM.append(num)

verificar_par_impar(NUM)