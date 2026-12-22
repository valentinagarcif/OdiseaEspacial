import math
import sys
import pygame


def leccion_energia(pantalla, reloj):
    grande = pygame.font.SysFont("arial", 30, bold=True)
    normal = pygame.font.SysFont("arial", 22)

    def escribir(texto, x, y, color=(255, 255, 255), fuente=normal):
        pantalla.blit(fuente.render(texto, True, color), (x, y))

    g, L = 9.8, 2.0                 # m/s², metros de cable
    inicial = math.radians(60)
    total = g * L * (1 - math.cos(inicial))
    angulo, giro = inicial, 0.0
    suelto = roce = False

    while True:
        dt = reloj.tick(60) / 1000
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if e.type != pygame.KEYDOWN:
                continue
            if e.key == pygame.K_SPACE:
                suelto = True
            if e.key == pygame.K_f:
                roce = not roce
            if e.key == pygame.K_r:
                angulo, giro, suelto = inicial, 0.0, False
            if e.key == pygame.K_RETURN and suelto:
                return

        if suelto:
            for _ in range(10):     # pasos pequeños = más precisión
                giro -= g / L * math.sin(angulo) * dt / 10
                if roce:
                    giro *= 1 - 0.2 * dt / 10
                angulo += giro * dt / 10

        movimiento = 0.5 * (L * giro) ** 2
        altura = g * L * (1 - math.cos(angulo))
        calor = max(total - movimiento - altura, 0)

        pantalla.fill((10, 10, 35))
        pivote = pygame.Vector2(330, 100)
        cuerpo = pivote + pygame.Vector2(math.sin(angulo), math.cos(angulo)) * L * 160
        pygame.draw.line(pantalla, (120, 120, 140), (30, 260), (630, 260), 1)
        pygame.draw.line(pantalla, (200, 200, 200), pivote, cuerpo, 3)
        pygame.draw.circle(pantalla, (220, 220, 230), cuerpo, 22)
        pygame.draw.circle(pantalla, (60, 160, 255), cuerpo, 13)

        for x, valor, color, nombre in ((660, altura, (80, 220, 120), "Altura"),
                                        (740, movimiento, (255, 90, 90), "Movim."),
                                        (820, calor, (255, 170, 50), "Calor")):
            alto = valor / total * 250
            pygame.draw.rect(pantalla, color, (x, 420 - alto, 50, alto))
            escribir(nombre, x - 5, 430)

        escribir("¿Puede subir más alto que al empezar?", 30, 30, fuente=grande)
        escribir("La energía no se crea ni se destruye: se transforma.", 30, 500, (0, 255, 255))
        escribir("ESPACIO: soltar   F: roce   R: reiniciar   ENTER: seguir", 30, 550, (255, 220, 120))
        pygame.display.flip()