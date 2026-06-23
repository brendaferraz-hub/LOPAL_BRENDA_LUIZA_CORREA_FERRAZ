lista_nome = []
lista_idade = []

def adicionar_valor ():
    escolha_adicionar = input("Escolha se quer adicionar nome (1) ou idade (2)")

    if escolha_adicionar == "1":
        nome_adicionado = input("Qual o nome?")
        lista_nome.append(nome_adicionado)
    elif escolha_adicionar == 2:
        idade_adicionada = int(input("Qual a idade?"))
        lista_idade.append (idade_adicionada)
    else:
        print("Opção inválida")

def remover_valor ():
    escolha_remover = input("Voce quer remover qual item? nome (1) e idade (2)")
    como_remover = input("Voce quer remover por conteúdo (1) ou por índice (2)?")

    if escolha_remover == "1":
        escolha = lista_nome
    elif escolha_remover == 2:
        escolha = lista_idade
    else:
        print("Opção inválida")
        return
    
    if como_remover == "1":
        valor_remover = input("Digite o conteudo que quer remover")
        if valor_remover in escolha:
            escolha.remove (valor_remover)
        else:
            print("Voce digitou um valor inexistente")
    
    elif como_remover == "2":
        valor_remover = int(input("Digite o conteudo de indice para remover"))
        
        if valor_remover in len(escolha):
            escolha.pop (valor_remover)
        else:
            print("Valor inexistente")

def visualizar_valor ():
    print (f"Lista de nomes: {lista_nome}")
    print (f"Lista de idades: {lista_idade}")
    


execucao_programa = True

while execucao_programa:

    print("""///// MENU PRINCIPAL ///// 
          1 - Adicionar 
          2- Remover 
          3 - Visualizar 
          4 - Sair
          """)
    opcao_menu = int(input("Querido usuário, digite uma das opções acima:"))

    if opcao_menu == 1:
        adicionar_valor ()
    elif opcao_menu == 2:
        remover_valor ()
    elif opcao_menu == 3:
        visualizar_valor ()
    elif opcao_menu == 4:
        print ("Voce encerrou o programa")
        execucao_programa

