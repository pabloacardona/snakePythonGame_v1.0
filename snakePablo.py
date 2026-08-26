"""
Snake básico en Python con pygame.
by pabloacardona

Instalación:
    pip install pygame

Ejecución:
    python snakePablo.py

Controles: flechas del teclado. ESC o cerrar ventana para salir.
"""

import pygame
import random

# config
ANCHO, ALTO = 600, 400          # dimensiones de la ventana en píxeles
TAMANIO_CELDA = 20      # tamaño de cada celda del grid (y de la serpiente/comida)
VELOCIDAD_INICIAL = 10      # frames por segundo al arrancar

NEGRO = (0, 0, 0)
VERDE = (0, 200, 0)
VERDE_CLARO = (0, 255, 0)
ROJO = (200, 0, 0)
BLANCO = (255, 255, 255)


def posicion_aleatoria():
    x = random.randrange(0, ANCHO // TAMANIO_CELDA) * TAMANIO_CELDA
    y = random.randrange(0, ALTO // TAMANIO_CELDA) * TAMANIO_CELDA
    return (x, y)


def dibujar_snake(pantalla, snake):
    for i, segmento in enumerate(snake):
        color = VERDE_CLARO if i == 0 else VERDE
        rect = pygame.Rect(segmento[0], segmento[1], TAMANIO_CELDA, TAMANIO_CELDA)
        pygame.draw.rect(pantalla, color, rect)
        pygame.draw.rect(pantalla, NEGRO, rect, 1)  # borde para separar segmentos


def mostrar_mensaje(pantalla, texto, fuente, color, y_offset=0):
    render = fuente.render(texto, True, color)
    rect = render.get_rect(center=(ANCHO // 2, ALTO // 2 + y_offset))
    pantalla.blit(render, rect)


def main():
    # arranque de loop de la partida
    pygame.init()
    pygame.font.init() 
    pantalla = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption("Snake")
    reloj = pygame.time.Clock()
    fuente = pygame.font.SysFont("arial", 28)
    fuente_chica = pygame.font.SysFont("arial", 18)

    while True:
        resultado = jugar(pantalla, reloj, fuente, fuente_chica)
        if resultado == "salir":
            break

    pygame.quit()


def jugar(pantalla, reloj, fuente, fuente_chica):
    # Estado inicial de la partida - ejecución de la partida
    x, y = ANCHO // 2, ALTO // 2
    snake = [(x, y)]                    # como empieza la serpiente
    direccion = (TAMANIO_CELDA, 0)      # empieza moviéndose a la derecha
    siguiente_direccion = direccion     # buffer para evitar giros ilegales en el mismo frame
    comida = posicion_aleatoria()
    puntaje = 0
    velocidad = VELOCIDAD_INICIAL
    game_over = False

    while True:
        # MANEJo de eventTos controles de teclado
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "salir"
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    return "salir"
                if not game_over:
                    # Cada condición evita invertir la dirección actual (chocar contra sí misma)
                    if evento.key == pygame.K_UP and direccion != (0, TAMANIO_CELDA):
                        siguiente_direccion = (0, -TAMANIO_CELDA)
                    elif evento.key == pygame.K_DOWN and direccion != (0, -TAMANIO_CELDA):
                        siguiente_direccion = (0, TAMANIO_CELDA)
                    elif evento.key == pygame.K_LEFT and direccion != (TAMANIO_CELDA, 0):
                        siguiente_direccion = (-TAMANIO_CELDA, 0)
                    elif evento.key == pygame.K_RIGHT and direccion != (-TAMANIO_CELDA, 0):
                        siguiente_direccion = (TAMANIO_CELDA, 0)
                else:
                    if evento.key == pygame.K_RETURN:
                        return "jugar_de_nuevo"

        # si no terminó la partida, actualiza estado.
        if not game_over:
            direccion = siguiente_direccion
            cabeza_x, cabeza_y = snake[0]
            nueva_cabeza = (cabeza_x + direccion[0], cabeza_y + direccion[1])

            # colision con bordes de ventana
            if (
                nueva_cabeza[0] < 0
                or nueva_cabeza[0] >= ANCHO
                or nueva_cabeza[1] < 0
                or nueva_cabeza[1] >= ALTO
            ):
                game_over = True
            # colision con el propio cuerpo de la serpiente
            elif nueva_cabeza in snake:
                game_over = True
            else:
                snake.insert(0, nueva_cabeza)  # avanza la cabeza
                if nueva_cabeza == comida:
                    puntaje += 1
                    comida = posicion_aleatoria()
                    while comida in snake:  # evita que la comida caiga sobre la serpiente
                        comida = posicion_aleatoria()
                    if puntaje % 5 == 0:
                        velocidad += 1  # aumenta la dificultad cada 5 puntos
                else:
                    snake.pop()  # si no comió, se "mueve" quitando la cola

        # Dibuja todo en pantalla
        pantalla.fill(NEGRO)
        rect_comida = pygame.Rect(comida[0], comida[1], TAMANIO_CELDA, TAMANIO_CELDA)
        pygame.draw.rect(pantalla, ROJO, rect_comida)
        dibujar_snake(pantalla, snake)

        texto_puntaje = fuente_chica.render(f"Puntaje: {puntaje}", True, BLANCO)
        pantalla.blit(texto_puntaje, (10, 10))

        if game_over:
            mostrar_mensaje(pantalla, "¡Perdiste!", fuente, BLANCO, -20)
            mostrar_mensaje(
                pantalla, "Presiona ENTER para jugar de nuevo", fuente_chica, BLANCO, 20
            )

        pygame.display.flip()   # actualiza la pantalla con lo dibujado
        reloj.tick(velocidad)   # limita el loop a "velocidad" fps


if __name__ == "__main__":
    main()
