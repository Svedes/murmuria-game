import pygame
from pygame.locals import *
import random
from random import randint


def itens(tela, x_novo, y_novo):

    rect_azul = pygame.draw.rect(tela, (0,0, 255), (x_novo, y_novo, 40, 40))
    reta = pygame.draw.line(tela, (255, 255, 255), (440, 360), (840, 360), 3)

    return rect_azul, reta

def spawnAleatorio():
    x_novo = randint(0, 1240)
    y_novo = randint(0, 680) 

    return x_novo, y_novo