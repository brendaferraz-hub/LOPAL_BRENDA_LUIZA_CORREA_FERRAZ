#Brenda Luiza Correa Ferraz - Exercício 04

# função dedicada a pesquisar se esse número existe no vetor.

def pesquisar_numero(vetor, numero_procurado):
    if numero_procurado in vetor:
        posicao = vetor.index(numero_procurado)
        print(f"O número {numero_procurado} existe no vetor na posição (índice): {posicao}")
    else:
        print(f"O número {numero_procurado} não existe no vetor.")
 
vetor = []
print("Preencha o vetor com 8 números inteiros:")
for i in range(8):
    vetor.append(int(input(f"Posição {i}: ")))
 
num_pesquisa = int(input("Digite um número para pesquisar no vetor: "))
pesquisar_numero(vetor, num_pesquisa)
