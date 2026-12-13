import pygame
from pygame.locals import *
import sys
from sys import exit
import config # ---> Importa as configurações do jogo
import jogador # ---> Importa o arquivo do jogador

tela, comprimento, largura = config.tela() # ---> Função que trás a tela e o tamanho

# Coordenadas do personagem
x = comprimento / 2
y = largura / 2

relogio = pygame.time.Clock()


while True:
    relogio.tick(60) # ---> FPS
    tela.fill((0, 0, 0))

    for event in pygame.event.get():
        if event.type == QUIT:
            exit()

    personagem = jogador.personagem(tela, x, y)

    x, y = jogador.movimentacao(x, y)

    
            

    pygame.display.update()
