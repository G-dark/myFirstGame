import pygame
from playable.Player import Player

# Inicializar Pygame
pygame.init()
pygame.font.init()

font = pygame.font.SysFont("Arial", 30)
# Configurar la ventana
WIDTH, HEIGHT = 1648, 928
GREEN_GRASS = (124, 252, 0)
BROWN_GROUND = (150, 75, 0)

screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("MotorRun")

# load images
ST_SC = pygame.image.load("assets/images/start_screen.png").convert_alpha()
BG_LVL = pygame.image.load("assets/images/lvlbackground.png").convert_alpha()
GROUND_1 = pygame.image.load("assets/images/ground1.png").convert_alpha()
GROUND_2 = pygame.image.load("assets/images/ground2.png").convert_alpha()
GROUND_3 = pygame.image.load("assets/images/ground3.png").convert_alpha()
GROUND_4 = pygame.image.load("assets/images/ground4.png").convert_alpha()
GROUND_5 = pygame.image.load("assets/images/ground5.png").convert_alpha()

NEEDLE_1 = pygame.image.load("assets/images/needles1.png").convert_alpha()
COIN_1 = pygame.image.load("assets/images/coin1.png").convert_alpha()
LIFE = pygame.image.load("assets/images/life.png").convert_alpha()
COIN_2 = pygame.image.load("assets/images/coin1.png").convert_alpha()

# create the platforms and complements for the levels
SCENES = [{
    # 0 fixed 1 movil
    # 0 horizontal 1 vertical 2 no aplica
    "platforms": [
             [pygame.transform.scale(GROUND_2, (800, 100)),
              pygame.transform.scale(GROUND_2, (800, 100))
              .get_rect(topleft=(50, 850)), 0, 0, 2],
             [pygame.transform.scale(GROUND_2, (150, 40)),
              pygame.transform.scale(GROUND_2, (150, 40))
              .get_rect(topleft=(200, 750)), 0, 0, 2],
             [pygame.transform.scale(GROUND_2, (150, 40)),
              pygame.transform.scale(GROUND_2, (150, 40))
              .get_rect(topleft=(450, 650)), 0, 0, 2],
             [pygame.transform.scale(GROUND_2, (150, 40)),
              pygame.transform.scale(GROUND_2, (150, 40))
              .get_rect(topleft=(650, 550)), 0, 0, 2],
             [pygame.transform.scale(GROUND_2, (150, 40)),
              pygame.transform.scale(GROUND_2, (150, 40))
              .get_rect(topleft=(900, 840)), 1, 2, 0],
    ],
    "coins": [
        [pygame.transform.scale(COIN_1, (40, 40)),
         pygame.transform.scale(COIN_1, (40, 40))
         .get_rect(topleft=(250, 500))],
        [pygame.transform.scale(COIN_1, (40, 40)),
         pygame.transform.scale(COIN_1, (40, 40))
         .get_rect(topleft=(500, 500))],
        [pygame.transform.scale(COIN_1, (40, 40)),
         pygame.transform.scale(COIN_1, (40, 40))
         .get_rect(topleft=(700, 500))]

    ],
    "needles": [
        [pygame.transform.scale(NEEDLE_1, (60, 40)),
         pygame.transform.scale(COIN_1, (60, 40))
         .get_rect(topleft=(200, 720))],
        [pygame.transform.scale(NEEDLE_1, (60, 40)),
         pygame.transform.scale(NEEDLE_1, (60, 40))
         .get_rect(topleft=(450, 620))],
        [pygame.transform.scale(NEEDLE_1, (60, 40)),
         pygame.transform.scale(NEEDLE_1, (60, 40))
         .get_rect(topleft=(650, 520))]

    ]

}]

# load the sounds

DAMAGE_SOUND = pygame.mixer.Sound("assets/sounds/punchsound.wav")

DAMAGE_SOUND.set_volume(1)

ejecutando = True
x, y = 50, 620
start = False
# Cargar imagen

player = Player(
    50, 620,
    "assets/images/player1Recto.png",
    "Edison",
    5
)
clock = pygame.time.Clock()
running = True
player_1_name = font.render("Jugador: " + player.get_name(), True, (0, 0, 0))
BACKGROUND_INIT = pygame.transform.scale(ST_SC, (WIDTH, HEIGHT))
BG_LVL = pygame.transform.scale(BG_LVL, (WIDTH, HEIGHT))
switch = 1
while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE:
                player.jump()

        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1 and not start:
                mouse_x, mouse_y = pygame.mouse.get_pos()
                if (
                    mouse_x <= 1000 and mouse_x >= 580
                    and mouse_y >= 496 and mouse_y <= 583
                        ):
                    start = True
    keys = pygame.key.get_pressed()

    if not start:
        screen.blit(BACKGROUND_INIT, (0, 0))
    else:
        screen.blit(BG_LVL, (0, 0))
    # Dibujar plataformas

    if start:
        # pygame.draw.rect(screen, (255, 255, 255), (0, 0, 1648, 120))
        screen.blit(player_1_name, (824, 50))
        LIFE = pygame.transform.scale(LIFE, (50, 50))
        if player.get_lifes() >= 1:
            screen.blit(LIFE, (1036, 50))
        if player.get_lifes() >= 2:
            screen.blit(LIFE, (1086, 50))
        if player.get_lifes() == 3:
            screen.blit(LIFE, (1136, 50))
        COIN_2 = pygame.transform.scale(COIN_2, (50, 50))
        money = font.render(str(player.get_coins()), True, (0, 0, 0))
        screen.blit(COIN_2, (1236, 50))
        screen.blit(money, (1300, 50))
        for scene in SCENES:
            # Actualizar personaje y colisiones
            player.update(keys, scene["platforms"], scene["coins"],
                          scene["needles"], DAMAGE_SOUND)
            for platform in scene["platforms"]:
                if platform[2] == 1:
                    for p2 in scene["platforms"]:
                        if (
                            platform[1].colliderect(p2[1]) and
                            p2[1] != platform[1]
                                ):
                            if platform[4] == 0:
                                platform[1].x = p2[1].right
                                switch *= -1

                        if platform[1].x > 1448:
                            switch = -1
                            platform[1].x = 1447

                    if platform[4] == 0:
                        platform[1].x = platform[1].x + (platform[3] * switch)

                        if player.get_rect().bottom == platform[1].top:
                            player.get_rect().x = player.get_rect().x
                            + (platform[3] * switch)
                            print("Hola")

                    if platform[4] == 1:
                        platform[1].y = platform[1].y + (platform[3] * switch)

                screen.blit(platform[0], platform[1])
            # Dibujar monedas
            for coin in scene["coins"]:
                screen.blit(coin[0], coin[1])
            # Dibujar agujas
            for needle in scene["needles"]:
                screen.blit(needle[0], needle[1])
        # Dibujar jugador
            player.draw(screen)

    # vertical lines
    pygame.draw.line(screen, (0, 0, 0), (0, 412), (1648, 412), 2)
    pygame.draw.line(screen, (0, 0, 0), (412, 0), (412, 928), 2)
    pygame.draw.line(screen, (0, 0, 0), (824, 0), (824, 928), 2)
    pygame.draw.line(screen, (0, 0, 0), (1236, 0), (1236, 928), 2)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
