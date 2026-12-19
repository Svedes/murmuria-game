import pygame
from pygame.locals import *
import random
from random import randint


def itens(tela, x_novo, y_novo, espessura_parede):

    rect_azul = pygame.draw.rect(tela, (0,0, 255), (x_novo, y_novo, 40, 40))
    rect_verde = pygame.draw.rect(tela, (0, 255, 0), (1280/2, 0, 160, espessura_parede))
    parede = pygame.draw.rect(tela, (255, 0, 0), (0, 0, 640, espessura_parede))
    parede2 = pygame.draw.rect(tela, (255, 0, 0), (800, 0, 480, espessura_parede))

    return rect_azul, rect_verde, parede, parede2

def spawnAleatorio():
    x_novo = randint(0, 1240)
    y_novo = randint(0, 680) 

    return x_novo, y_novo