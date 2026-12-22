import sys
import pygame

ESCALA = 200  # 200 píxeles = 1 metro


def contar_historia(pantalla, reloj):
    grande = pygame.font.SysFont("arial", 34, bold=True)
    normal = pygame.font.SysFont("arial", 24)

    def escribir(texto, x, y, color=(255, 255, 255), fuente=normal):
        pantalla.blit(fuente.render(texto, True, color), (x, y))

    fase = "adivinar"
    voto = None
    mas = False
    x_balon = x_roca = 200.0

    while True:
        dt = reloj.tick(60) / 1000
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if e.type != pygame.KEYDOWN:
                continue
            if fase == "adivinar" and e.key in (pygame.K_1, pygame.K_2):
                voto = e.key
                fase = "empujar"
            elif fase == "empujar" and e.key == pygame.K_SPACE:
                fase = "mirar"
            elif fase == "mirar":
                if e.key == pygame.K_r:
                    x_balon = x_roca = 200.0
                    fase = "empujar"
                if e.key == pygame.K_TAB:
                    mas = not mas
                if e.key == pygame.K_RETURN:
                    return

        if fase == "mirar":
            # Mismo empujón (0.1 N·s): velocidad = empujón / masa
            x_balon = min(x_balon + 0.1 / 0.1 * ESCALA * dt, 820)
            x_roca = min(x_roca + 0.1 / 5 * ESCALA * dt, 820)

        pantalla.fill((10, 10, 35))
        pygame.draw.circle(pantalla, (255, 90, 90), (x_balon, 220), 40)
        pygame.draw.circle(pantalla, (255, 255, 255), (x_balon, 220), 40, 4)
        pygame.draw.circle(pantalla, (150, 140, 130), (x_roca, 380), 16)
        escribir("1. Balón de playa", 40, 150)
        escribir("2. Roca", 40, 320)

        if fase == "adivinar":
            escribir("¿Cuál tiene MÁS MASA?", 40, 40, fuente=grande)
            escribir("Pulsa 1 o 2", 40, 500, (255, 220, 120))
        elif fase == "empujar":
            escribir("Démosles el mismo empujón", 40, 40, fuente=grande)
            escribir("Pulsa ESPACIO", 40, 500, (255, 220, 120))
        else:
            acierto = "¡Acertaste!" if voto == pygame.K_2 else "¡Sorpresa!"
            escribir(acierto + " La roca tiene más masa", 40, 40, fuente=grande)
            escribir("Más masa: cuesta más cambiar su movimiento.", 40, 90)
            escribir("Masa: 0.1 kg   Volumen: 33 litros", 420, 150)
            escribir("Masa: 5 kg   Volumen: 2 litros", 420, 320)
            if mas:
                escribir("Densidad = masa / volumen", 40, 440, (0, 255, 255))
                escribir("Balón: 0.003 kg/L   Roca: 2.5 kg/L", 40, 470, (0, 255, 255))
            escribir("R: repetir   TAB: saber más   ENTER: continuar", 40, 540, (255, 220, 120))

        pygame.display.flip()