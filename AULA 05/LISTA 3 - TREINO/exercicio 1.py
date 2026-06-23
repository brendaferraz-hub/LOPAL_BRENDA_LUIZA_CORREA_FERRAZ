
from math import pi

print ("Esse programa calculará o volume do cilindro!")

altura = float(input("Digite o valor da altura:"))

raio = float(input("Digite o valor do raio:"))

def volume_cilindro (altura, raio):
    volume = pi * (raio**2) * altura
    return

resultado =  volume_cilindro (altura,raio)

print (resultado)

print (f"valor só com duas casas decimais {resultado:..2}")
