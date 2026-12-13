import pygame
from pygame.locals import *
import sys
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
protagonista = jogador.Personagem(x, y, vida, velocidade)

relogio = pygame.time.Clock()


while True:
    relogio.tick(60) # ---> FPS
    tela.fill((0, 0, 0))

    for event in pygame.event.get():
        if event.type == QUIT:
            exit()

    protagonista.movimentacao()
    protagonista.desenhar(tela)

    rect_azul = coletaveis.itens(tela)


    
            

    pygame.display.update()
