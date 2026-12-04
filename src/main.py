import pygame
from playable.Player import Player


# Inicializar Pygame
pygame.init()

# Configurar la ventana
ANCHO, ALTO = 800, 600
ventana = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("MotorRun")



# Colores
BLANCO = (255, 255, 255)
AZUL = (0, 0, 255)


ejecutando = True
x, y = 0, 500
ancho, alto = 50, 50
velocidad = 5
player = Player(x, y, "src\\assets\\images\\character1.png", "Edison",
                velocidad)
GRAVITY_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(GRAVITY_EVENT, 1000)
gravity = False
pressed = False
block = False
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
    player.move(teclas, gravity, block)

    # Dibujar en pantalla
    ventana.fill(BLANCO)
    player.draw(ventana)

    pygame.display.flip()  # Actualizar pantalla
pygame.quit()
