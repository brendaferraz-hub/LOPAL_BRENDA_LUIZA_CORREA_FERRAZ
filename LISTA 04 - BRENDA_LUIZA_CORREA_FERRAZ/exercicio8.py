#Brenda Luiza Corrêa Ferraz - exercício 8

notas = {"Ana": 8.5, "Bruno": 7.0, "Carla": 9.2, "Diego": 6.8}

for nome, nota in notas.items():
    if nota >= 7.0:
        situacao = "Aprovado"
    else:
        situacao = "Recuperação"

    print(f"{nome}: {nota} - {situacao}")