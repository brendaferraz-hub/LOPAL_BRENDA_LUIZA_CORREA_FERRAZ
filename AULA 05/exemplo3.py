idade = 18

def muda_idade ():
    global idade 

    idade = 16

    return idade

print ("Idade antes de mudar", idade)

print ("Idade depois de mudar", muda_idade())
