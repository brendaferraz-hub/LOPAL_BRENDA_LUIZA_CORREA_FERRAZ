#Brenda Luiza Corrêa Ferraz - exercício 9

agenda = {}

while True:
    nome = input("Digite o nome (ou 'sair' para encerrar): ")
    if nome.lower() == "sair":
        break

    telefone = input(f"Digite o telefone de {nome}: ")
    
    agenda[nome] = telefone

print("\nAgenda Completa")
print(agenda)