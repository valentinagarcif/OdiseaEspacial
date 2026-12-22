import sys
import pygame


# Cada escena: líneas de texto. ¡Agrega las tuyas!
ESCENAS = [
    ["Capítulo 1: Despertar",
     "Abres los ojos. Estás en tu nave... y todo flota."],
    ["Una roca, una pluma y un globo pasan frente a ti.",
     "Todo lo que ocupa espacio y tiene masa es MATERIA."],
    ["VOLUMEN: cuánto espacio ocupa algo.",
     "El globo ocupa mucho espacio. La roca, poco."],
    ["MASA: cuánta materia tiene algo.",
     "Empujas la roca y el globo: la roca cuesta más moverla."],
    ["Piensa: ¿algo más grande siempre tiene más masa?",
     "Decide tu respuesta antes de continuar."],
    ["¡No! El globo es más grande, pero tiene menos masa.",
     "DENSIDAD: cuánta masa cabe en cierto volumen."],
]


def contar_historia(pantalla, reloj):
    fuente = pygame.font.SysFont("arial", 26)
    i = 0
    while i < len(ESCENAS):
        reloj.tick(60)
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
                i += 1
        if i >= len(ESCENAS):
            break

        pantalla.fill((10, 10, 35))
        for n, linea in enumerate(ESCENAS[i]):
            texto = fuente.render(linea, True, (255, 255, 255))
            pantalla.blit(texto, (60, 220 + n * 50))
        ayuda = fuente.render("ESPACIO para continuar", True, (255, 220, 120))
        pantalla.blit(ayuda, (60, 500))
        pygame.display.flip()