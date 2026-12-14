jogos = int(input("Intruduza o numero de jogos"))
vitorias = int (input("Intruduza o numero de viorias "))
empates = int(input("Intruduza numero de empates"))

# Calcular os numeros possiveis
pontos_possiveis = jogos * 3 

# Calcular os pontos obtidos
pontos_obtidos = (vitorias * 3) + empates

# Verifar se a campanha foi positiva ou negativa
if vitorias > jogos / 2:
 print("Muito bom, campanha positiva")
else:
 print("campanha negativa")

 # Apresentar os resultados
 print("Pontos possíveis:", pontos_possiveis)
 print("Pontos obtidos;", pontos_obtidos)