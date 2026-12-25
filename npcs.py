import pygame
from pygame.locals import *

class Jorge:
    def __init__(self, posicao_x, posicao_y, falas):
        self.posicao_x = posicao_x
        self.posicao_y = posicao_y
        self.falas = falas
        self.indice_falas = 0
        self.falando = False



    # Desenha o personagem
    def desenhar(self, tela):
         npc = pygame.draw.rect(tela, (255, 222, 33), (self.posicao_x, self.posicao_y, 50, 50))

         return npc

    # Método que avalia a distância do personagem com o npc
    def perto(self, protagonista):
        if abs(self.posicao_x - protagonista.x) <= 70 and abs(self.posicao_y - protagonista.y) <= 70:
            return True

        return False

    # Métodos para fala do npc
    def conversar(self):
        if not self.falando:
            self.falando = True
            self.indice_falas = 0

        else:
            self.indice_falas += 1
            if self.indice_falas >= len(self.falas):
                self.falando = False
                self.indice_falas = 0

    def fala_atual(self):
        return self.falas[self.indice_falas]
