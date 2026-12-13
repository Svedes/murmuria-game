import pygame
from pygame.locals import *

pygame.init()


def tela():
    comprimento = 1280
    largura = 720

    tela = pygame.display.set_mode((comprimento, largura))

    pygame.display.set_caption(("Tela de teste"))

    return tela, comprimento, largura





    