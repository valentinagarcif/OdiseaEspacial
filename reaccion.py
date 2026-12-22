import sys
import pygame


def leccion_reaccion(pantalla, reloj):
    grande = pygame.font.SysFont("arial", 30, bold=True)
    normal = pygame.font.SysFont("arial", 22)

    def escribir(texto, y, color=(255, 255, 255), fuente=normal):
        pantalla.blit(fuente.render(texto, True, color), (40, y))

    x = caja = 450.0
    lado = 0  # -1 izquierda, 1 derecha, 0 sin lanzar

    while True:
        dt = reloj.tick(60) / 1000
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if e.type != pygame.KEYDOWN:
                continue
            if lado == 0 and e.key == pygame.K_LEFT:
                lado = -1
            if lado == 0 and e.key == pygame.K_RIGHT:
                lado = 1
            if e.key == pygame.K_r:
                x, caja, lado = 450.0, 450.0, 0
            if e.key == pygame.K_RETURN and x <= 180:
                return

        # Caja: 5 kg a 4 m/s. Astronauta: 200 kg a 0.1 m/s, en sentido contrario
        if x > 180:
            caja += lado * 4 * 150 * dt
            x -= lado * 0.1 * 150 * dt * 4   # tiempo acelerado x4

        pantalla.fill((10, 10, 35))
        pygame.draw.rect(pantalla, (130, 140, 160), (0, 200, 150, 220), border_radius=20)
        pygame.draw.circle(pantalla, (255, 220, 120), (100, 310), 30)
        pygame.draw.rect(pantalla, (220, 220, 230), (x - 14, 300, 28, 40), border_radius=8)
        pygame.draw.circle(pantalla, (220, 220, 230), (x, 285), 18)
        pygame.draw.circle(pantalla, (60, 160, 255), (x, 285), 11)
        pygame.draw.rect(pantalla, (220, 80, 60), (caja + 16, 310, 26, 20))

        escribir("Sin propulsores. ¿Cómo vuelves a la nave?", 30, fuente=grande)
        if lado == 0:
            escribir("Lanza la caja: flecha IZQUIERDA o DERECHA", 520, (255, 220, 120))
        elif x <= 180:
            escribir("¡A salvo! Lanzaste la caja y ella te empujó al lado contrario.", 480)
            escribir("Tercera ley de Newton: toda acción tiene una reacción.", 515, (0, 255, 255))
            escribir("R: repetir   ENTER: continuar", 560, (255, 220, 120))
        else:
            escribir("Observa hacia dónde te mueves...  (tiempo x4)", 480)
            escribir("R: intentar de nuevo", 560, (255, 220, 120))

        pygame.display.flip()