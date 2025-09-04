# - jogo de caça ao queijo - ideia
# - revisar o conteúdo
# - elementos principais
#  - personagem - rato
#  - objeto - queijo (encontrar o queijo)
#  - procurar e achar o queijo

import random 

# user = ["rato comum","rato amarelo","comum","amarelo"]
# a = 1 #rato
# b = 2 #rato amarelo
# c = 3 #ratoeira
# d = 4 ##queijo
# e = 5 #queijo podre



lugares = ["cozinha","sala de estar","quarto","varanda"]
tentativas = 0

print("Bem-Vindo! Agora você é um rato, e precisa achar o queijo em um dos quatros cômodos. ")
user = (input("Começaremos com a escolha do rato, temos o Rato Comum e o Rato Amarelo. Qual sua escolha?: "))
lugares = str(input("Temos a cozinha, sala de estar, quarto e a varanda, qual desejea procurar primeiro?: "))

while False != lugares: 
    
    for lugar in lugares:
        if lugar == "quarto":
            print("Verificando o quarto...")
            print("         ")
            print("{user} encontrou o 🧀, PARABÉNS!")
            continue
        elif "quarto" != "sala de estar":
            print("Procurando na sala de estar...")
            print("         ")
        else:
            print("Procurando na varanda...")
            print("         ")
            print("VOCÊ MORREU AO ENCONTRAR A RATOEIRA! ") 
    break
      

    

    
