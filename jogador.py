import pygame
from pygame.locals import *

class Personagem:
    def __init__(self, x, y, vida, velocidade, comprimento_personagem, largura_personagem):
        self.x = x
        self.y = y
        self.vida = vida
        self.velocidade = velocidade
        self.comprimento_personagem = comprimento_personagem
        self.largura_personagem = largura_personagem


    def desenhar(self, tela):
        rect_personagem = pygame.draw.rect(tela, (255, 255, 255), (self.x, self.y, self.comprimento_personagem, self.largura_personagem))

        return rect_personagem

    def movimentacao(self):

        if pygame.key.get_pressed()[K_w]:
            self.y -= self.velocidade

        if pygame.key.get_pressed()[K_s]:
            self.y += self.velocidade

        if pygame.key.get_pressed()[K_a]:
            self.x -= self.velocidade

        if pygame.key.get_pressed()[K_d]:
            self.x += self.velocidade

        return self.x, self.y




