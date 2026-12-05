import pygame
from playable.Player import Player
from playable.Background import Background

# Inicializar Pygame
pygame.init()

# Configurar la ventana
ANCHO, ALTO = 1648, 928
ventana = pygame.display.set_mode((ANCHO, ALTO))

pygame.display.set_caption("MotorRun")


# Colores
BLANCO = (255, 255, 255)
AZUL = (0, 0, 255)


ejecutando = True
x, y = 50, 620
velocidad = 5
# Cargar imagen

player = Player(x, y, "assets/images/player1Recto.png", "Edison",
                velocidad)
GRAVITY_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(GRAVITY_EVENT, 1000)
gravity = False
pressed = False
block = False
start = True
background = Background("assets/images/background.png", ANCHO, ALTO)
# Bucle principal
ejecutando = True
while ejecutando:
    pygame.time.delay(30)  # Controla la velocidad del juego

    # Manejo de eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            ejecutando = False
        elif event.type == GRAVITY_EVENT:
            gravity = True
        elif event.type == pygame.KEYDOWN:
            if (event.type == pygame.K_UP and not pressed):
                pressed = True
                block = True
        elif event.type == pygame.KEYUP:
            if (event.type == pygame.K_UP):
                block = False
                pressed = False
        else:
            gravity = False
    # Capturar teclas presionadas
    teclas = pygame.key.get_pressed()
    x, y = player.move(teclas, gravity, block)

# escribir la logica para cambiar el fondo

    if x > ANCHO - 100 and start:
        if start:
            start = False
            x = 50
            y = 420
        background.change_background("assets/images/background2.png")
        background.draw(ventana)

        # change position of player if it goes out of the screen
        player.change_position(x, y)
    else:
        background.draw(ventana)
    # Dibujar en pantalla
    player.draw(ventana)

    pygame.display.flip()  # Actualizar pantalla
pygame.quit()
