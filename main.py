import pygame
from pygame.locals import *
from sys import exit
import config # ---> Importa as configurações do jogo
import jogador # ---> Importa o arquivo do jogador
import coletaveis # ---> Importa os coletáveis do jogo

pygame.init() # ---> Inicializa o pygame

tela, comprimento, largura = config.tela() # ---> Função que trás a tela e o tamanho

# Informações do personagem
x = comprimento / 2
y = largura / 2
velocidade = 10
vida = 3
protagonista = jogador.Personagem(x, y, vida, velocidade) # ---> Classe personagem

# Configurações 
relogio = pygame.time.Clock()
fonte = pygame.font.SysFont('arial', 40, True, True)
ambiente_atual = "casa"


x_novo, y_novo = coletaveis.spawnAleatorio() # ---> Coordenadas aleatórias que o bloco azul vai aparecer
pontos = 0


while True:

    relogio.tick(60) # ---> FPS
    mensagem = f'pontos: {pontos}'
    texto_formatado = fonte.render(mensagem, True, (255, 255, 255))
     # ---> Texto que aparece na tela

    # Ambientação

    if ambiente_atual == "casa":
        tela.fill((221, 184, 135))


    elif ambiente_atual == "natureza":
        tela.fill((124, 252, 0))




    for event in pygame.event.get():
        if event.type == QUIT:
            exit()

        # Apertar E pra interagir com objetos
        # if event.type == pygame.KEYDOWN: # ---> Tecla de interação com itens e objetos
            # if event.key == pygame.K_e:
                # interagiu = True



    # Desenhar objetos, movimentação do personagem e spawn aleatório do coletável
    protagonista.movimentacao() 



    # Colisões com as paredes da tela
    if ambiente_atual == "casa":
        if protagonista.x <= 30:
            protagonista.x = 30

        if protagonista.y <= 30:
            protagonista.y = 29 # ---> Posibilita que ele toque a porta e entre na condição de passar pela porta

        if protagonista.x > comprimento - 32: # ---> Comprimento - comprimento do personagem
            protagonista.x = comprimento - 32

        if protagonista.y > largura - 32: # ---> Largura - largura do personagem
            protagonista.y = largura - 32



    elif ambiente_atual == "natureza":
        
        if protagonista.x <= 0:
            protagonista.x = 0

        if protagonista.x >= 1280 - 32:
            protagonista.x = 1280 - 32

        if protagonista.y <= 0:
            protagonista.y = 0

        if protagonista.y >= 720 - 32:
            protagonista.y = 720 - 32




    # Desenhar personagem
    personagem = protagonista.desenhar(tela) # ---> Função da classe personagem que desenha um quadrado branco




    # Desenhar ambientes
    if ambiente_atual == "casa":
        rect_azul, rect_verde, parede, parede2 = coletaveis.itens(tela, x_novo, y_novo) # ---> Faz o desenho do bloco azul



        # Colisões com objetos 
        if personagem.colliderect(rect_azul): # ---> Condição de colisão
            x_novo, y_novo = coletaveis.spawnAleatorio() # ---> Novas coordenadas para o bloco azul
            pontos += 1

        if personagem.colliderect(rect_verde):
            ambiente_atual = "natureza"
            protagonista.y = 600
            protagonista.x = 640



    elif ambiente_atual == "natureza":
        porta = pygame.draw.rect(tela, (101, 67, 33), (600, 690, 160, 30))
        amarelo = pygame.draw.rect(tela, (255, 222, 33), (563, 378, 50, 50))


        if personagem.colliderect(porta):
            ambiente_atual = "casa"
            protagonista.x = 640
            protagonista.y = 80
    
    
    tela.blit(texto_formatado, (0, 400))
    pygame.display.update()
