import pygame
import random

pygame.init()


PRETO = (0, 0, 0)
AZUL = (0, 120, 255)
AMARELO = (255, 230, 0)
BRANCO = (255, 255, 255)


LARGURA = 500
ALTURA = 400


janela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Pegue a Estrelinha!")

relogio = pygame.time.Clock()


jogador = pygame.Rect(230, 180, 40, 40)
vel = 5


estrela = pygame.Rect(random.randint(20, 460), random.randint(20, 360), 25, 25)

pontos = 0
rodando = True

while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False


    teclas = pygame.key.get_pressed()

    if teclas[pygame.K_LEFT]:
        jogador.x -= vel
    if teclas[pygame.K_RIGHT]:
        jogador.x += vel
    if teclas[pygame.K_UP]:
        jogador.y -= vel
    if teclas[pygame.K_DOWN]:
        jogador.y += vel


    jogador.x = max(0, min(LARGURA - jogador.width, jogador.x))
    jogador.y = max(0, min(ALTURA - jogador.height, jogador.y))


    if jogador.colliderect(estrela):
        pontos += 1
        estrela.x = random.randint(20, 460)
        estrela.y = random.randint(20, 360)


    janela.fill(PRETO)


    pygame.draw.rect(janela, AZUL, jogador)


    pygame.draw.rect(janela, AMARELO, estrela)


    fonte = pygame.font.Font(None, 35)
    texto = fonte.render(f"Pontos: {pontos}", True, BRANCO)
    janela.blit(texto, (10, 10))

    pygame.display.update()
    relogio.tick(30)

pygame.quit()
