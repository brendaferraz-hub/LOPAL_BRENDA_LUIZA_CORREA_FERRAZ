#Brenda Luiza Corrêa Ferraz - exercício 13


turma = {"Ana": [8.0, 7.5, 9.0], "Bruno": [6.0, 5.5, 7.0], "Carla": [9.5, 8.0, 10.0],}

for aluno, lista_notas in turma.items():
    media = sum(lista_notas) / len(lista_notas)
    print(f"Aluno(a): {aluno} | Média: {media:.1f}")