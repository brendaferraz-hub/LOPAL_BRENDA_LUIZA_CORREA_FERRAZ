# Final, inicio e passo definido pelo usuario


inicio = int(input("Digite um valor do inicio:"))

final = int(input("Digite um valor para ser o final do FOR:"))

passo = int(input("Digite um valor para ser o passi do FOR:"))

for valor in range (inicio, final, passo):
    print("O valor é:", valor)