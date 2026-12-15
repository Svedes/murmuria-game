import pygame

pygame.init()
tela = pygame.display.set_mode((1280, 736))
clock = pygame.time.Clock()

# Jogador e gatilho (porta)
jogador = pygame.Rect(100, 350, 32, 32)
porta_caverna = pygame.Rect(1200, 350, 32, 64)

# 1. Variável de controle de ambiente
ambiente_atual = "floresta"

rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    # Movimentação básica
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_RIGHT]:
        jogador.x += 5

    # 2. Lógica e desenho por ambiente
    if ambiente_atual == "floresta":
        tela.fill((34, 139, 34))  # Fundo verde (floresta)
        pygame.draw.rect(tela, (139, 69, 19), porta_caverna)  # Desenha a porta

        # 3. Gatilho de troca ao colidir com a porta
        if jogador.colliderect(porta_caverna):
            ambiente_atual = "caverna"
            jogador.topleft = (50, 350)  # Reposiciona o jogador na entrada do novo mapa

    elif ambiente_atual == "caverna":
        tela.fill((40, 40, 40))  # Fundo cinza escuro (caverna)
        # Aqui você desenha os obstáculos, inimigos e portas da caverna

    # Desenha o jogador em qualquer ambiente
    pygame.draw.rect(tela, (255, 0, 0), jogador)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()