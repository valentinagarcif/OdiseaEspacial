import sys
import pygame


def leccion_luna(pantalla, reloj):
    grande = pygame.font.SysFont("arial", 32, bold=True)
    normal = pygame.font.SysFont("arial", 22)

    def escribir(texto, x, y, color=(255, 255, 255), fuente=normal):
        pantalla.blit(fuente.render(texto, True, color), (x, y))

    cayendo = False
    t = 0.0

    while True:
        dt = reloj.tick(60) / 1000
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if e.type != pygame.KEYDOWN:
                continue
            if e.key == pygame.K_SPACE:
                cayendo, t = True, 0.0
            if e.key == pygame.K_RETURN and t > 2:
                return

        if cayendo:
            t += dt

        # Caída de 2 metros (150 píxeles = 1 metro)
        tierra = min(0.5 * 9.8 * t**2, 2) * 150
        pluma_tierra = min(1.0 * t, 2) * 150   # el aire la frena (simplificado)
        luna = min(0.5 * 1.62 * t**2, 2) * 150

        pantalla.fill((10, 10, 35))
        pygame.draw.rect(pantalla, (60, 140, 80), (0, 470, 450, 130))
        pygame.draw.rect(pantalla, (120, 120, 125), (450, 470, 450, 130))
        escribir("¿Qué cae primero?", 310, 20, fuente=grande)
        escribir("TIERRA (con aire)", 140, 80)
        escribir("LUNA (sin aire)", 600, 80)

        for x, y_martillo, y_pluma in ((120, tierra, pluma_tierra), (570, luna, luna)):
            y = 150 + y_martillo
            pygame.draw.rect(pantalla, (150, 100, 60), (x - 4, y - 10, 8, 30))
            pygame.draw.rect(pantalla, (180, 180, 190), (x - 18, y - 20, 36, 14))
            pygame.draw.ellipse(pantalla, (240, 240, 255), (x + 140, 150 + y_pluma, 14, 34))

        if t > 2:
            escribir("Martillo de 5 kg. Masa: igual en los dos lugares.", 30, 490)
            escribir("Peso: 49 N en la Tierra, 8 N en la Luna.", 30, 520)
            escribir("ESPACIO: repetir   ENTER: continuar", 30, 560, (255, 220, 120))
        else:
            escribir("Apuesta y pulsa ESPACIO", 30, 500, (255, 220, 120))

        pygame.display.flip()