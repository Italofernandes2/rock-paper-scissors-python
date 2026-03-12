#Jogo de Pedra, Papel e tesoura
#Importando aleatoridade
import random

print("-----------------------------------")
print("Olá, vamos jogar pedra, papel ou tesoura?")
print("-----------------------------------")

placar = {
    "jogador" : 0,
    "robo" : 0,
    "empates" : 0
}
historico = [] #Guardar todas as rodadas
jogar = "s" #Para uso do while

#Entrada de dados 
while jogar == "s":
    opcoes = ["pedra", "papel", "tesoura"]
    jogador = input("Esolha (Pedra, Papel ou tesoura) ")
    print("-----------------------------------")
    robo = random.choice(opcoes)

    #Manipular corretamente a entrada do jogador
    jogador_limpo = jogador.lower().strip()
    robo_limpo = robo.lower().strip()
    historico.append((jogador_limpo,robo_limpo))

    #Condicionais caso o jogador escolha opção inválida
    if jogador_limpo not in opcoes:
        print("Escolha inválida.\nReinicie o jogo.")
        print("-----------------------------------")

    #Adicionando condicionais caso o jogador vença
    elif (jogador_limpo == "pedra" and robo_limpo == "tesoura") or (jogador_limpo == "papel" and robo_limpo == "pedra") or jogador_limpo == "tesoura" and robo_limpo == "papel":
        print("O robô escolheu: ",robo)
        print("-----------------------------------")
        print(f"Como você escolheu {jogador_limpo}, você é o vendedor")
        print("Parabéns! \nDa próxima vez não vou deixar você vencer!")
        placar["jogador"] += 1
        print("-----------------------------------")

    #Condicional caso o robo vença
    elif (jogador_limpo == "pedra" and robo_limpo == "papel") or (jogador_limpo == "papel" and robo_limpo == "tesoura") or jogador_limpo == "tesoura" and robo_limpo == "pedra":
        print("O robô escolheu: ",robo)
        print("-----------------------------------")
        print(f"Como você escolheu {jogador_limpo}, o robô é o vendedor")
        print("Mais sorte na próxima!")
        placar["robo"] +=1
        print("-----------------------------------")

    #Condição caso empate
    elif (jogador_limpo == "pedra" and robo_limpo == "pedra") or (jogador_limpo == "papel" and robo_limpo == "papel") or (jogador_limpo == "tesoura" and robo_limpo == "tesoura"):
        print("O robô escolheu: ",robo)
        print("-----------------------------------")
        print("Empatamos!")
        placar["empates"] +=1
        print("-----------------------------------")

    #Mostrar o placar
    print ("Placar atual: ")
    print("Jogador:", placar["jogador"])
    print("Robô: ", placar["robo"])
    print("Empates: ",placar["empates"])
    print("-----------------------------------")

    #Respondendo o loop
    jogar = input("Quer jogar novamente? (s/n)"). lower()
    print("-----------------------------------")

#Histórico das rodadas
print("Histórico de partidas:")
for rodada in historico:
    print("Jogador:", rodada[0], "| Robô:", rodada[1])

#Caso o jogador escolha n
print("-----------------------------------")
print("Placar final:")
print("Jogador:", placar["jogador"])
print("Robô:", placar["robo"])
print("Empates:", placar["empates"])
print("-----------------------------------")
print("Volte outra hora para jogarmos mais!")
print("-----------------------------------")