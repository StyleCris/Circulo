import pygame


pygame.init()

ANCHO = 800
ALTO = 600

ventana = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Mi interfaz")

clock = pygame.time.Clock()

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    ventana.fill((0, 0, 0))
    pygame.draw.circle(
    ventana,
    (0, 255, 0),
    (400, 300),
    50
    )
    pygame.display.update()

    clock.tick(60)

pygame.quit()