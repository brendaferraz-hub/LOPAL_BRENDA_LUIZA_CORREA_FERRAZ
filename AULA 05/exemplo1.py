#M´RTODO COMUM DE SOMAR 

num1 = 10
num2 = 20

# variável auxiliar guarda o valor 
resultado = num1 + num2
print ("O resultado da soma é:")

print ("O resultado é:", num1 + num2)

#função de soma 
def calcula_soma (num1 ):
        #parametros ficam dentro do () para serem declarados 

    resultado = num1 + num2
    # a função gera outro "num1"/"num2" pois a função está isolada (nao conversa com as que estão fora)
    print ("O resultado é:", resultado)


calcula_soma(2,8)
