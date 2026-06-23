#Brenda Luiza Corrêa Ferraz - exercício 11

def maior_nota(dicionario_notas):
    melhor_aluno = ""
    maior_valor = -1 

    for aluno, nota in dicionario_notas.items():
        if nota > maior_valor:
            maior_valor = nota
            melhor_aluno = aluno

    return melhor_aluno


notas_q6 = {"Ana": 8.5, "Bruno": 7.0, "Carla": 9.2, "Diego": 6.8}
aluno_destaque = maior_nota(notas_q6)

print(f"O aluno com a maior nota é {aluno_destaque} (Nota: {notas_q6[aluno_destaque]})")