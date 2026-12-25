import pygame
from pygame.locals import *
from sys import exit
import config # ---> Importa as configurações do jogo
import jogador # ---> Importa o arquivo do jogador
import coletaveis # ---> Importa os coletáveis do jogo
import npcs

pygame.init() # ---> Inicializa o pygame

tela, comprimento, largura = config.tela() # ---> Função que trás a tela e o tamanho

# Informações do personagem
x = comprimento / 2
y = largura / 2
velocidade = 10
vida = 3
comprimento_personagem = 32
largura_personagem = 32
protagonista = jogador.Personagem(x, y, vida, velocidade, comprimento_personagem, largura_personagem) # ---> Classe personagem

# Npc
posicao_x = 563
posicao_y = 378
fonte_npc = pygame.font.SysFont("arial", 26)
falas = ["Olá tudo bem, me chamo Jorge", "A natureza é linda, não é mesmo?", "Bom, tenho que ir, o dever me chama"]
npc_teste = npcs.Jorge(posicao_x, posicao_y, falas)




# Configurações 
espessura_parede = 30
relogio = pygame.time.Clock()
fonte = pygame.font.SysFont('arial', 40, True, True)
ambiente_atual = "casa"


x_novo, y_novo = coletaveis.spawnAleatorio() # ---> Coordenadas aleatórias que o bloco azul vai aparecer
pontos = 0


while True:
    interagiu = False
    relogio.tick(60) # ---> FPS
    mensagem = f'pontos: {pontos}'
    texto_formatado = fonte.render(mensagem, True, (255, 255, 255))
     # ---> Texto que aparece na tela

    # Ambientação

    if ambiente_atual == "casa":
        tela.fill((221, 184, 135))


    elif ambiente_atual == "natureza":
        tela.fill((124, 252, 0))



    # Eventos
    for event in pygame.event.get():
        if event.type == QUIT:
            exit()

        # Apertar E pra interagir com objetos
        if event.type == pygame.KEYDOWN: # ---> Tecla de interação com itens e objetos
            if event.key == pygame.K_e:
                interagiu = True



    # Desenhar objetos, movimentação do personagem e spawn aleatório do coletável
    protagonista.movimentacao() 



    # Colisões com as paredes da tela
    if ambiente_atual == "casa":
        if protagonista.x <= espessura_parede:
            protagonista.x = espessura_parede

        if protagonista.y <= espessura_parede:
            protagonista.y = espessura_parede - 1 # ---> Posibilita que ele toque a porta e entre na condição de passar pela porta

        if protagonista.x > comprimento - comprimento_personagem: # ---> Comprimento - comprimento do personagem
            protagonista.x = comprimento - comprimento_personagem

        if protagonista.y > largura - largura_personagem: # ---> Largura - largura do personagem
            protagonista.y = largura - largura_personagem



    elif ambiente_atual == "natureza":
        
        if protagonista.x <= 0:
            protagonista.x = 0

        if protagonista.x >= comprimento - comprimento_personagem:
            protagonista.x = comprimento - comprimento_personagem

        if protagonista.y <= 0:
            protagonista.y = 0

        if protagonista.y >= largura - largura_personagem:
            protagonista.y = largura - largura_personagem

        




    # Desenhar personagem
    personagem = protagonista.desenhar(tela) # ---> Função da classe personagem que desenha um quadrado branco




    # Desenhar ambientes
    if ambiente_atual == "casa":
        rect_azul, rect_verde, parede, parede2 = coletaveis.itens(tela, x_novo, y_novo, espessura_parede) # ---> Faz o desenho do bloco azul



        # Colisões com objetos 
        if personagem.colliderect(rect_azul): # ---> Condição de colisão
            x_novo, y_novo = coletaveis.spawnAleatorio() # ---> Novas coordenadas para o bloco azul
            pontos += 1

        if personagem.colliderect(rect_verde):
            ambiente_atual = "natureza"
            protagonista.y = 600
            protagonista.x = 640



    elif ambiente_atual == "natureza":

        jorge = npc_teste.desenhar(tela)
        porta = pygame.draw.rect(tela, (101, 67, 33), (600, 690, 160, 30))


        if npc_teste.perto(protagonista) == True:
            if interagiu:
                npc_teste.conversar()
        # Caso o jogador andar para longe, fecha o diálogo
        else:
            npc_teste.falando = False
            npc_teste.indice_falas = 0


        # Se o diálogo estiver aberto, desenha o dialogo
        if npc_teste.falando:
            # Retângulos que vão representar a aba de fala do npc
            pygame.draw.rect(tela, (0, 0, 0), (140, 520, 1000, 140))
            pygame.draw.rect(tela, (255, 222, 33), (140, 520, 1000, 140), 4)

            # Renderização da fala atual do npc
            texto_jorge = fonte_npc.render(npc_teste.fala_atual(), True, (255, 255, 255))
            tela.blit(texto_jorge, (170, 550)) # ---> Posição que vai ficar o texto
        


    

        if personagem.colliderect(porta):
            ambiente_atual = "casa"
            protagonista.x = 640
            protagonista.y = 80
    







    
    tela.blit(texto_formatado, (0, 400))
    pygame.display.update()
