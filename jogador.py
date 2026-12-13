import pygame
from pygame.locals import *

def personagem(tela, x, y):

    rect = pygame.draw.rect(tela, (255, 255, 255), (x, y, 50, 50))

    return rect





def movimentacao(x, y):

    if pygame.key.get_pressed()[K_w]:
        y -= 5

    if pygame.key.get_pressed()[K_s]:
        y += 5

    if pygame.key.get_pressed()[K_a]:
        x -= 5

    if pygame.key.get_pressed()[K_d]:
        x += 5

    return x, y