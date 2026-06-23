#Brenda Luiza Corrêa Ferraz - exercício 15

funcionarios = {}

while True:
    nome = input("\nNome do funcionário (ou 'sair' para finalizar): ").strip()
    if nome.lower() == "sair":
        break

    setor = input(f"Setor de {nome}: ")
    salario = float(input(f"Salário de {nome}: R$ "))

    funcionarios[nome] = {"salario": salario, "setor": setor}

print("\n Relatório de Funcionários")
for nome, dados in funcionarios.items():
    print(
        f"Nome: {nome} | Setor: {dados['setor']} | Salário: R$ {dados['salario']:.2f}"
    )


if funcionarios:
    maior_salario = -1
    func_rico = ""

    for nome, dados in funcionarios.items():
        if dados["salario"] > maior_salario:
            maior_salario = dados["salario"]
            func_rico = nome

    print("\n Maior Salário")
    print(
        f"Funcionário: {func_rico} | Setor: {funcionarios[func_rico]['setor']} | Salário: R$ {maior_salario:.2f}"
    )
else:
    print("\nNenhum funcionário foi cadastrado.")