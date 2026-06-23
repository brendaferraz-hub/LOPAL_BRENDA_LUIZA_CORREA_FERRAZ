#Brenda Luiza Correa Ferraz - Exercício 07

#vetor de 10 elementos inteiros e calcular a média do vetor (preencher um vetor de 10 elementos inteiros e calcular a média.)

def processar_estatisticas():
    vetor = []
    for i in range(10):
        vetor.append(int(input("num: ")))
        
    soma = 0
    multiplos_5 = 0
    entre_10_e_30 = 0
    
    maior = vetor[0]
    menor = vetor[0]
    
    for x in vetor:
        soma = soma + x
        
        if x % 5 == 0:
            multiplos_5 = multiplos_5 + 1
            
        if x > 10 and x < 30:
            entre_10_e_30 = entre_10_e_30 + 1
            
        if x > maior:
            maior = x
            
        if x < menor:
            menor = x
            
    media = soma / 10
    
    print("Média:", media)
    print("Múltiplos de 5:", multiplos_5)
    print("Entre 10 e 30:", entre_10_e_30)
    print("Maior número:", maior)
    print("Menor número:", menor)

processar_estatisticas()