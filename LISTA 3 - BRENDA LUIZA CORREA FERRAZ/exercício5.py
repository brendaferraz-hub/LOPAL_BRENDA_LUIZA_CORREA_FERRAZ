#Brenda Luiza Correa Ferraz - Exercício 05

#receber vetor, mostrar e informar quantos números são maior que 30

def analisar_vetor(vetor):
    print("Vetor digitado:", vetor)
    
    quant_maior_30 = 0
    soma_maior_30 = 0
    
    for num in vetor:
        if num > 30:
            quant_maior_30 = quant_maior_30 + 1
            soma_maior_30 = soma_maior_30 + num
            
    print("Quantidade de números maiores que 30:", quant_maior_30)
    print("Soma dos números maiores que 30:", soma_maior_30)

vetor_dados = []
print("Digite 8 numeros:")
for i in range(8):
   valor = int(input("Digite um num: "))
   vetor_dados.append(valor)

analisar_vetor(vetor_dados)