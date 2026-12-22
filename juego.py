import random
import pygame
from historia import contar_historia
from luna import leccion_luna
from reaccion import leccion_reaccion
from energia import leccion_energia
from orbitas import leccion_orbitas

pygame.init()
pantalla = pygame.display.set_mode((900, 600))
pygame.display.set_caption("Odisea Espacial")
reloj = pygame.time.Clock()

inicio = pygame.Vector2(150, 300)
pos = inicio.copy()
vel = pygame.Vector2(0, 0)
agujero = pygame.Vector2(600, 300)
estrellas = [(random.randrange(900), random.randrange(600)) for _ in range(150)]

contar_historia(pantalla, reloj)
leccion_luna(pantalla, reloj)
leccion_reaccion(pantalla, reloj)
leccion_energia(pantalla, reloj)
leccion_orbitas(pantalla, reloj)
corriendo = True
while corriendo:
    dt = min(reloj.tick(60) / 1000, 0.05)
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False

    t = pygame.key.get_pressed()
    empuje = pygame.Vector2(t[pygame.K_RIGHT] - t[pygame.K_LEFT],
                            t[pygame.K_DOWN] - t[pygame.K_UP])

    # Ley del inverso del cuadrado
    hacia = agujero - pos
    if hacia.length() > 0:
        d = max(hacia.length(), 40)
        vel += hacia.normalize() * (2_000_000 / d**2) * dt

    vel += empuje * 200 * dt
    pos += vel * dt
    pos.x %= 900
    pos.y %= 600

    # Horizonte de sucesos: vuelves al inicio
    if pos.distance_to(agujero) < 45:
        pos = inicio.copy()
        vel.update(0, 0)

    # Fondo y estrellas
    pantalla.fill((10, 10, 35))
    for estrella in estrellas:
        pygame.draw.circle(pantalla, (255, 255, 255), estrella, 1)

    # Agujero negro
    pygame.draw.circle(pantalla, (255, 150, 50), agujero, 48)
    pygame.draw.circle(pantalla, (0, 0, 0), agujero, 42)

    # Astronauta: traje, casco y visor
    pygame.draw.rect(pantalla, (220, 220, 230), (pos.x - 8, pos.y, 16, 18), border_radius=5)
    pygame.draw.circle(pantalla, (220, 220, 230), pos + (0, -10), 10)
    pygame.draw.circle(pantalla, (60, 160, 255), pos + (0, -10), 6)

    pygame.display.flip()

pygame.quit()