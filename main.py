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
protagonista = jogador.Personagem(x, y, vida, velocidade) # ---> Classe personagem

# Configurações 
relogio = pygame.time.Clock()
fonte = pygame.font.SysFont('arial', 40, True, True)


x_novo, y_novo = coletaveis.spawnAleatorio() # ---> Coordenadas aleatórias que o bloco azul vai aparecer
pontos = 0

while True:
    relogio.tick(60) # ---> FPS
    tela.fill((0, 0, 0))
    mensagem = f'pontos: {pontos}'
    texto_formatado = fonte.render(mensagem, True, (255, 255, 255)) # ---> Texto que aparece na tela


    for event in pygame.event.get():
        if event.type == QUIT:
            exit()



    # Desenhar objetos, movimentação do personagem e spawn aleatório do coletável
    protagonista.movimentacao() 
    personagem = protagonista.desenhar(tela) # ---> Função da classe personagem que desenha um quadrado branco

    rect_azul, reta = coletaveis.itens(tela, x_novo, y_novo) # ---> Faz o desenho do bloco azul

    if personagem.colliderect(rect_azul): # ---> Condição de colisão
        x_novo, y_novo = coletaveis.spawnAleatorio() # ---> Novas coordenadas para o bloco azul
        pontos += 1



    # Colisões com a parede da tela
    if protagonista.x < 0:
        protagonista.x = 0

    if protagonista.x > comprimento - 50: # ---> Comprimento - comprimento do personagem
        protagonista.x = comprimento - 50

    if protagonista.y < 0:
        protagonista.y = 0

    if protagonista.y > largura - 50: # ---> Largura - largura do personagem
        protagonista.y = largura - 50


    

    



    tela.blit(texto_formatado, (0, 0))
    pygame.display.update()
