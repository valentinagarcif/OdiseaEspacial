import pygame

pygame.init()
pantalla = pygame.display.set_mode((900, 600))
pygame.display.set_caption("Laboratorio: flotar de verdad")
reloj = pygame.time.Clock()
fuente = pygame.font.SysFont("arial", 22)

ESCALA = 50     # 50 píxeles = 1 metro
MASA = 200      # kg: astronauta + traje (aprox.)
FUERZA = 30     # N: propulsores (aprox.)

pos = pygame.Vector2(9, 6)
vel = pygame.Vector2(0, 0)
rastro = []


def flecha(inicio, vector, color):
    if vector.length() > 1:
        fin = inicio + vector
        pygame.draw.line(pantalla, color, inicio, fin, 4)
        pygame.draw.circle(pantalla, color, fin, 7)


corriendo = True
while corriendo:
    dt = reloj.tick(60) / 1000
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False

    t = pygame.key.get_pressed()
    empuje = pygame.Vector2(t[pygame.K_RIGHT] - t[pygame.K_LEFT],
                            t[pygame.K_DOWN] - t[pygame.K_UP])

    vel += empuje * FUERZA / MASA * dt   # a = F / m
    pos += vel * dt
    pos.x %= 18
    pos.y %= 12

    pantalla.fill((10, 10, 35))
    rastro.append(pos * ESCALA)
    rastro = rastro[-3600:]
    for punto in rastro:
        pygame.draw.circle(pantalla, (0, 255, 255), punto, 3)

    pygame.draw.circle(pantalla, (220, 220, 230), pos * ESCALA, 20)
    flecha(pos * ESCALA, vel * 80, (80, 220, 120))    # verde: velocidad
    flecha(pos * ESCALA, empuje * 70, (255, 90, 90))  # roja: fuerza

    datos = f"Masa: {MASA} kg   Velocidad: {vel.length():.2f} m/s"
    pantalla.blit(fuente.render(datos, True, (255, 220, 120)), (20, 20))
    pygame.display.flip()

pygame.quit()