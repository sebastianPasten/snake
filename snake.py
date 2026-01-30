import pygame
import random
import sys

# --------------------
# Inicialización
# --------------------
pygame.init()
pygame.mixer.init()

# Sonidos
eat_sound = pygame.mixer.Sound("sounds/comer.wav")
gameover_sound = pygame.mixer.Sound("sounds/perder.wav")

# Música de fondo
pygame.mixer.music.load("sounds/fondo2.mp3")
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1)

ANCHO = 600
ALTO = 400
TAM_CELDA = 20
FPS = 10

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Juego de la Culebra 🐍")
reloj = pygame.time.Clock()

# Colores
NEGRO = (0, 0, 0)
BLANCO = (255, 255, 255)
VERDE = (0, 200, 0)
ROJO = (200, 0, 0)

# --------------------
# Variables del juego
# --------------------
direccion = "RIGHT"
snake = [(100, 100), (80, 100), (60, 100)]
comida = (random.randrange(0, ANCHO, TAM_CELDA),
          random.randrange(0, ALTO, TAM_CELDA))
puntaje = 0
pausado = False

# --------------------
# Funciones
# --------------------
def dibujar_snake():
    for x, y in snake:
        pygame.draw.rect(pantalla, VERDE, (x, y, TAM_CELDA, TAM_CELDA))

def dibujar_comida():
    pygame.draw.rect(pantalla, ROJO, (*comida, TAM_CELDA, TAM_CELDA))

def mover_snake():
    global puntaje, comida

    x, y = snake[0]

    if direccion == "UP":
        y -= TAM_CELDA
    elif direccion == "DOWN":
        y += TAM_CELDA
    elif direccion == "LEFT":
        x -= TAM_CELDA
    elif direccion == "RIGHT":
        x += TAM_CELDA

    nueva_cabeza = (x, y)
    snake.insert(0, nueva_cabeza)

    if nueva_cabeza == comida:
        eat_sound.play()
        puntaje += 1
        comida = (random.randrange(0, ANCHO, TAM_CELDA),
                  random.randrange(0, ALTO, TAM_CELDA))
    else:
        snake.pop()

def mostrar_puntaje():
    fuente = pygame.font.SysFont("Arial", 20)
    texto = fuente.render(f"Puntaje: {puntaje}", True, BLANCO)
    pantalla.blit(texto, (10, 10))

def reiniciar_juego():
    global snake, direccion, comida, puntaje, pausado

    snake = [(100, 100), (80, 100), (60, 100)]
    direccion = "RIGHT"
    comida = (random.randrange(0, ANCHO, TAM_CELDA),
              random.randrange(0, ALTO, TAM_CELDA))
    puntaje = 0
    pausado = False
    pygame.mixer.music.play(-1)

def game_over():
    pygame.mixer.music.stop()
    gameover_sound.play()

    fuente = pygame.font.SysFont("Arial", 40)
    texto = fuente.render("GAME OVER", True, ROJO)
    subtexto = pygame.font.SysFont("Arial", 20).render(
        "Presiona R para reiniciar", True, BLANCO
    )

    pantalla.fill(NEGRO)
    pantalla.blit(texto, (ANCHO//2 - 120, ALTO//2 - 40))
    pantalla.blit(subtexto, (ANCHO//2 - 120, ALTO//2 + 10))
    pygame.display.flip()

    esperando = True
    while esperando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_r:
                    reiniciar_juego()
                    esperando = False

def mostrar_pausa():
    fuente = pygame.font.SysFont("Arial", 40)
    texto = fuente.render("PAUSA", True, BLANCO)
    subtexto = pygame.font.SysFont("Arial", 20).render(
        "Presiona ESPACIO para continuar", True, BLANCO
    )

    pantalla.blit(texto, (ANCHO//2 - 60, ALTO//2 - 40))
    pantalla.blit(subtexto, (ANCHO//2 - 160, ALTO//2 + 10))

# --------------------
# Bucle principal
# --------------------
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE:
                pausado = not pausado

            if not pausado:
                if evento.key == pygame.K_UP and direccion != "DOWN":
                    direccion = "UP"
                elif evento.key == pygame.K_DOWN and direccion != "UP":
                    direccion = "DOWN"
                elif evento.key == pygame.K_LEFT and direccion != "RIGHT":
                    direccion = "LEFT"
                elif evento.key == pygame.K_RIGHT and direccion != "LEFT":
                    direccion = "RIGHT"

    if not pausado:
        mover_snake()

    cabeza_x, cabeza_y = snake[0]
    if (cabeza_x < 0 or cabeza_x >= ANCHO or
        cabeza_y < 0 or cabeza_y >= ALTO or
        snake[0] in snake[1:]):
        game_over()

    pantalla.fill(NEGRO)
    dibujar_snake()
    dibujar_comida()
    mostrar_puntaje()

    if pausado:
        mostrar_pausa()

    pygame.display.flip()
    reloj.tick(FPS)
