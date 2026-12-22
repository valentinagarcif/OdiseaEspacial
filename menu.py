import math
import random
import sys
import pygame

from historia import contar_historia
from luna import leccion_luna
from reaccion import leccion_reaccion
from energia import leccion_energia
from orbitas import leccion_orbitas

pygame.init()
pantalla = pygame.display.set_mode((900, 600), pygame.SCALED)
pygame.display.set_caption("Odisea Espacial")
reloj = pygame.time.Clock()
titulo = pygame.font.SysFont("segoeui", 52, bold=True)
texto = pygame.font.SysFont("segoeui", 24)

CAPITULOS = [("Masa y volumen", contar_historia, (255, 110, 110)),
             ("Caída en la Luna", leccion_luna, (190, 190, 215)),
             ("Acción y reacción", leccion_reaccion, (255, 180, 70)),
             ("Energía", leccion_energia, (90, 225, 140)),
             ("Órbitas", leccion_orbitas, (80, 200, 255))]

fondo = pygame.Surface((900, 600))
for y in range(600):
    p = y / 600
    pygame.draw.line(fondo, (8 + 30 * p, 8 + 8 * p, 30 + 50 * p), (0, y), (900, y))


def brillo(radio, color):
    capa = pygame.Surface((radio * 2, radio * 2), pygame.SRCALPHA)
    for r in range(radio, 0, -3):
        alfa = int(110 * (1 - r / radio) ** 1.5)
        pygame.draw.circle(capa, (*color, alfa), (radio, radio), r)
    return capa


nebulosa = brillo(260, (150, 80, 255))
halo = brillo(140, (80, 180, 255))
estrellas = [(random.randrange(900), random.randrange(600), random.random() * 6)
             for _ in range(160)]
elegido = 0

while True:
    reloj.tick(60)
    tiempo = pygame.time.get_ticks() / 1000
    tarjetas = [pygame.Rect(60, 170 + i * 80, 460, 66) for i in range(len(CAPITULOS))]
    abrir = False

    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_DOWN:
                elegido = (elegido + 1) % len(CAPITULOS)
            if e.key == pygame.K_UP:
                elegido = (elegido - 1) % len(CAPITULOS)
            if e.key == pygame.K_RETURN:
                abrir = True
        if e.type in (pygame.MOUSEMOTION, pygame.MOUSEBUTTONDOWN):
            for i, r in enumerate(tarjetas):
                if r.collidepoint(e.pos):
                    elegido = i
                    abrir = e.type == pygame.MOUSEBUTTONDOWN

    if abrir:
        CAPITULOS[elegido][1](pantalla, reloj)
        continue

    pantalla.blit(fondo, (0, 0))
    pantalla.blit(nebulosa, (500, -80))
    for x, y, fase in estrellas:
        luz = 150 + int(100 * math.sin(tiempo * 2 + fase))
        pygame.draw.aacircle(pantalla, (luz, luz, luz), (x, y), 1.5)

    pantalla.blit(titulo.render("ODISEA ESPACIAL", True, (255, 255, 255)), (60, 40))
    pantalla.blit(texto.render("Elige tu misión", True, (160, 200, 255)), (64, 115))

    for i, (nombre, _, color) in enumerate(CAPITULOS):
        r = tarjetas[i].move(18, 0) if i == elegido else tarjetas[i]
        pygame.draw.rect(pantalla, (50, 45, 100) if i == elegido else (28, 26, 62), r, border_radius=18)
        if i == elegido:
            pygame.draw.rect(pantalla, color, r, 3, border_radius=18)
        pygame.draw.aacircle(pantalla, color, (r.x + 38, r.centery), 17)
        pantalla.blit(texto.render(nombre, True, (255, 255, 255)), (r.x + 75, r.y + 16))

    # Astronauta flotando
    x, y = 720, 330 + math.sin(tiempo * 1.5) * 18
    pantalla.blit(halo, (x - 140, y - 140))
    blanco = (232, 234, 245)
    pygame.draw.rect(pantalla, (150, 155, 180), (x - 55, y - 10, 110, 90), border_radius=22)
    for dx in (-62, 36):
        pygame.draw.rect(pantalla, blanco, (x + dx, y + 2, 26, 70), border_radius=13)
    for dx in (-36, 8):
        pygame.draw.rect(pantalla, blanco, (x + dx, y + 70, 28, 62), border_radius=14)
    pygame.draw.rect(pantalla, blanco, (x - 42, y - 5, 84, 92), border_radius=30)
    pygame.draw.aacircle(pantalla, blanco, (x, y - 45), 52)
    pygame.draw.ellipse(pantalla, (30, 60, 130), (x - 38, y - 76, 76, 58))
    pygame.draw.ellipse(pantalla, (130, 210, 255), (x - 26, y - 68, 24, 14))
    pygame.draw.rect(pantalla, (255, 130, 80), (x - 18, y + 20, 36, 22), border_radius=6)

    pygame.display.flip()