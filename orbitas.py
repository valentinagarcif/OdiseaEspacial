import sys
import pygame


def leccion_orbitas(pantalla, reloj):
    grande = pygame.font.SysFont("arial", 30, bold=True)
    normal = pygame.font.SysFont("arial", 22)

    def escribir(texto, y, color=(255, 255, 255), fuente=normal):
        pantalla.blit(fuente.render(texto, True, color), (30, y))

    centro = pygame.Vector2(450, 310)
    inicio = centro + (0, -130)
    GM = 3_000_000                      # planeta a escala
    circular = (GM / 130) ** 0.5
    fuerza = 0.5
    pos, vel, rastro = inicio.copy(), pygame.Vector2(0, 0), []
    volando = False

    while True:
        dt = reloj.tick(60) / 1000
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if e.type != pygame.KEYDOWN:
                continue
            if e.key == pygame.K_UP:
                fuerza = min(round(fuerza + 0.1, 1), 1.5)
            if e.key == pygame.K_DOWN:
                fuerza = max(round(fuerza - 0.1, 1), 0.2)
            if e.key == pygame.K_SPACE:
                pos, rastro, volando = inicio.copy(), [], True
                vel = pygame.Vector2(circular * fuerza, 0)
            if e.key == pygame.K_RETURN:
                return

        if volando:
            for _ in range(10):
                hacia = centro - pos
                vel += hacia.normalize() * GM / hacia.length_squared() * dt / 10
                pos += vel * dt / 10
                if pos.distance_to(centro) < 100:
                    volando = False
                    break
            rastro = (rastro + [pos.copy()])[-1500:]

        pantalla.fill((10, 10, 35))
        pygame.draw.circle(pantalla, (60, 130, 220), centro, 100)
        pygame.draw.polygon(pantalla, (150, 120, 90), [(430, 212), (450, 180), (470, 212)])
        for punto in rastro:
            pygame.draw.circle(pantalla, (0, 255, 255), punto, 2)
        pygame.draw.circle(pantalla, (255, 220, 120), pos, 8)

        escribir("El cañón de Newton", 15, fuente=grande)
        escribir(f"Velocidad: {fuerza} (1.0 = órbita circular)", 60)
        escribir("Misión: que la bala nunca toque el planeta", 520, (0, 255, 255))
        escribir("Flechas ↑↓: velocidad   ESPACIO: disparar   ENTER: seguir", 560, (255, 220, 120))
        pygame.display.flip()