#Brenda Luiza Correa Ferraz - Exercício 06

#calcular e armazenar a média e também a situação do aluno: AP ou RP

def calcular_situacao(notas1, notas2):
    medias = []
    situacoes = []
    
    for i in range(len(notas1)):
        media = (notas1[i] + notas2[i]) / 2
        medias.append(media)
        
        if media >= 7.0:
            situacoes.append("APROVADO")
        else:
            situacoes.append("REPROVADO")
            
    return medias, situacoes

nomes = []
notas_p1 = []
notas_p2 = []

print("Cadastro de 15 alunos:")
for i in range(15):
    print("")
    nome = input("Nome do aluno: ")
    p1 = float(input("Nota 1: "))
    p2 = float(input("Nota 2: "))
    
    nomes.append(nome)
    notas_p1.append(p1)
    notas_p2.append(p2)

media_aluno, status_aluno = calcular_situacao(notas_p1, notas_p2)

print("")
print("RELATÓRIO FINAL")
for i in range(15):
    print("Aluno:", nomes[i], "- Média:", media_aluno[i], "- Status:", status_aluno[i])