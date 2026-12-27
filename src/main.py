import pygame
from playable.Player import Player
from Utils.Utils import Cloner
from Utils.Utils import Responsive


pygame.mixer.pre_init(
    frequency=44100,
    size=-16,
    channels=2,
    buffer=1024
)

# Inicializar Pygame
pygame.init()
pygame.font.init()

font = pygame.font.SysFont("Arial", 30)


# Configurar la ventana
GAME_WIDTH, GAME_HEIGHT = 1648, 928
GAME_SURFACE = pygame.Surface((GAME_WIDTH, GAME_HEIGHT))

screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)

pygame.display.set_caption("MotorRun")

# load images
ST_SC = pygame.image.load("assets/images/start_screen.png").convert_alpha()
BG_LVL = pygame.image.load("assets/images/lvlbackground.png").convert_alpha()
LOOSER_SC = pygame.image.load("assets/images/looser_screen.png").convert_alpha()
GROUND_1 = pygame.image.load("assets/images/ground1.png").convert_alpha()
GROUND_2 = pygame.image.load("assets/images/ground2.png").convert_alpha()
GROUND_3 = pygame.image.load("assets/images/ground3.png").convert_alpha()
GROUND_4 = pygame.image.load("assets/images/ground4.png").convert_alpha()
GROUND_5 = pygame.image.load("assets/images/ground5.png").convert_alpha()
MOTO_1 = pygame.image.load("assets/images/moto1.png")

NEEDLE_1 = pygame.image.load("assets/images/needles1.png").convert_alpha()
COIN_1 = pygame.image.load("assets/images/coin1.png").convert_alpha()
LIFE = pygame.image.load("assets/images/life.png").convert_alpha()
COIN_2 = pygame.image.load("assets/images/coin1.png").convert_alpha()

# create the platforms and complements for the levels
LVLS = [{"scenes": [{
    # 0 fixed 1 movil
    # 0 horizontal 1 vertical 2 no aplica
    "platforms": [
             [pygame.transform.scale(GROUND_2, (800, 100)),
              pygame.transform.scale(GROUND_2, (800, 100))
              .get_rect(topleft=(0, 860)), 0, 0, 2],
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
             [pygame.transform.scale(GROUND_5, (250, 40)),
              pygame.transform.scale(GROUND_5, (250, 40))
              .get_rect(topleft=(1400, 840)), 0, 0, 2]
    ],
    "coins": [
        [pygame.transform.scale(COIN_1, (40, 40)),
         pygame.transform.scale(COIN_1, (40, 40))
         .get_rect(topleft=(270, 700))],
        [pygame.transform.scale(COIN_1, (40, 40)),
         pygame.transform.scale(COIN_1, (40, 40))
         .get_rect(topleft=(520, 600))],
        [pygame.transform.scale(COIN_1, (40, 40)),
         pygame.transform.scale(COIN_1, (40, 40))
         .get_rect(topleft=(710, 510))]

    ],
    "needles": [
        [pygame.transform.scale(NEEDLE_1, (60, 40)),
         pygame.transform.scale(COIN_1, (50, 30))
         .get_rect(topleft=(200, 720))],
        [pygame.transform.scale(NEEDLE_1, (60, 40)),
         pygame.transform.scale(NEEDLE_1, (50, 30))
         .get_rect(topleft=(450, 620))],
        [pygame.transform.scale(NEEDLE_1, (60, 40)),
         pygame.transform.scale(NEEDLE_1, (50, 30))
         .get_rect(topleft=(650, 520))]

    ],
    "cosmetics": []

}, {
    # 0 fixed 1 movil
    # 0 horizontal 1 vertical 2 no aplica
    "platforms": [
             [pygame.transform.scale(GROUND_5, (250, 40)),
              pygame.transform.scale(GROUND_5, (250, 40))
              .get_rect(topleft=(0, 840)), 0, 0, 2],
             [pygame.transform.scale(GROUND_2, (250, 40)),
              pygame.transform.scale(GROUND_2, (250, 40))
              .get_rect(topleft=(251, 750)), 0, 0, 2],
             [pygame.transform.scale(GROUND_2, (150, 40)),
              pygame.transform.scale(GROUND_2, (150, 40))
              .get_rect(topleft=(502, 620)), 0, 0, 2],
             [pygame.transform.scale(GROUND_2, (300, 50)),
              pygame.transform.scale(GROUND_2, (300, 50))
              .get_rect(topleft=(652, 840)), 0, 0, 2]

    ],
    "coins": [
        [pygame.transform.scale(COIN_1, (40, 40)),
         pygame.transform.scale(COIN_1, (40, 40))
         .get_rect(topleft=(900, 820))],
        [pygame.transform.scale(COIN_1, (40, 40)),
         pygame.transform.scale(COIN_1, (40, 40))
         .get_rect(topleft=(950, 820))],
        [pygame.transform.scale(COIN_1, (40, 40)),
         pygame.transform.scale(COIN_1, (40, 40))
         .get_rect(topleft=(1000, 820))]

    ],
    "needles": [
        [pygame.transform.scale(NEEDLE_1, (60, 40)),
         pygame.transform.scale(NEEDLE_1, (50, 30))
         .get_rect(topleft=(251, 720))],
        [pygame.transform.scale(NEEDLE_1, (60, 40)),
         pygame.transform.scale(NEEDLE_1, (50, 30))
         .get_rect(topleft=(502, 600))],
        [pygame.transform.scale(NEEDLE_1, (60, 40)),
         pygame.transform.scale(NEEDLE_1, (50, 30))
         .get_rect(topleft=(652, 820))]

    ],
    "cosmetics": [
        [pygame.transform.scale(MOTO_1, (160, 130)),
         pygame.transform.scale(MOTO_1, (160, 130))
         .get_rect(topleft=(700, 740))],
    ]

}]
}]

LVLS_COPY = Cloner.copy_scenes(LVLS)
# load the sounds

DAMAGE_SOUND = pygame.mixer.Sound("assets/sounds/punchsound.wav")

DAMAGE_SOUND.set_volume(1)

SOUNDTRACK = pygame.mixer.music.load("assets/sounds/soundtrack.wav")

pygame.mixer.music.set_volume(0.4)

pygame.mixer.music.play(-1)

ejecutando = True
x, y = 0, 620
start = False
# Cargar imagen

player = Player(
    0, 620,
    "assets/images/player1Recto.png",
    "Edison",
    5
)
clock = pygame.time.Clock()
running = True
player_1_name = font.render("Jugador: " + player.get_name(), True, (0, 0, 0))
BACKGROUND_INIT = pygame.transform.scale(ST_SC, (GAME_WIDTH, GAME_HEIGHT))
BG_LVL = pygame.transform.scale(BG_LVL, (GAME_WIDTH, GAME_HEIGHT))
LOOSER_SC = pygame.transform.scale(LOOSER_SC, (GAME_WIDTH, GAME_HEIGHT))
switch = 1
separator = 0
indexLvl = 0
indexScene = 0
looser_screen = False
btn_play = Responsive.responsive_button(
    screen, 0.3433, 0.5207, 0.3002, 0.1105
)

btn_options = Responsive.responsive_button(
    screen, 0.3433, 0.6397, 0.3002, 0.1031
)

btn_exit = Responsive.responsive_button(
    screen, 0.3439, 0.7481, 0.2996, 0.1020
)

btn_menu = Responsive.responsive_button(
    screen,
    0.1406,
    0.7758,
    0.3457,
    0.1817
)

btn_replay = Responsive.responsive_button(
    screen,
    0.4994,
    0.7758,
    0.3481,
    0.1817
)
while running:

    # fit the screen of the client
    # calculate the scale factor
    screen_width, screen_height = screen.get_size()

    scale = min(screen_width/GAME_WIDTH, screen_height/GAME_HEIGHT)

    new_width = int(GAME_WIDTH * scale)
    new_height = int(GAME_HEIGHT * scale)

    scaled_surface = pygame.transform.scale(
     GAME_SURFACE, (new_width, new_height))

    # centrar videojuego
    x = (screen_width - new_width) // 2
    y = (screen_height-new_height) // 2

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
        if event.type == pygame.KEYDOWN and player.get_lifes() > 0:

            if event.key == pygame.K_SPACE:
                if player.on_ground:
                    player.jump()

        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1 and not start:

                if btn_play.collidepoint(event.pos):
                    print("Jugar")
                    start = True

                elif btn_options.collidepoint(event.pos):
                    print("Opciones")

                elif btn_exit.collidepoint(event.pos):
                    print("Salir")
                    pygame.quit()

            if event.button == 1 and looser_screen:
                if btn_menu.collidepoint(event.pos):
                    print("Volver al menú principal")
                    start = False
                elif btn_replay.collidepoint(event.pos):
                    print("Volver a jugar")
                    player.set_lifes(3)
                    player.set_coins(0)
                    player.get_rect().x = 0
                    player.get_rect().y = 0
                    LVLS = Cloner.copy_scenes(LVLS_COPY)
                    player.change_skin(player.frames[2],
                                       "assets/images/player1Recto.png")
                    indexScene = 0

    keys = pygame.key.get_pressed()

    if not start:
        GAME_SURFACE.blit(BACKGROUND_INIT, (0, 0))
        if not pygame.mixer.music.get_busy():
            pygame.mixer.music.play(-1)
    else:
        GAME_SURFACE.blit(BG_LVL, (0, 0))
    # Dibujar plataformas

    if start:
        pygame.mixer.music.stop()
        # pygame.draw.rect(screen, (255, 255, 255), (0, 0, 1648, 120))
        GAME_SURFACE.blit(player_1_name, (824, 50))
        LIFE = pygame.transform.scale(LIFE, (50, 50))
        if player.get_lifes() >= 1:
            GAME_SURFACE.blit(LIFE, (1036, 50))
        if player.get_lifes() >= 2:
            GAME_SURFACE.blit(LIFE, (1086, 50))
        if player.get_lifes() == 3:
            GAME_SURFACE.blit(LIFE, (1136, 50))
        COIN_2 = pygame.transform.scale(COIN_2, (50, 50))
        money = font.render(str(player.get_coins()), True, (0, 0, 0))
        GAME_SURFACE.blit(COIN_2, (1236, 50))
        GAME_SURFACE.blit(money, (1300, 50))

        # Actualizar personaje y colisiones
        player.update(keys, LVLS[indexLvl]["scenes"][indexScene]["platforms"],
                      LVLS[indexLvl]["scenes"][indexScene]["coins"],
                      LVLS[indexLvl]["scenes"][indexScene]["needles"],
                      LVLS[indexLvl]["scenes"][indexScene]["cosmetics"],
                      DAMAGE_SOUND, font, GAME_SURFACE)
        for platform in LVLS[indexLvl]["scenes"][indexScene]["platforms"]:
            if platform[2] == 1:
                for p2 in LVLS[indexLvl]["scenes"][indexScene]["platforms"]:
                    if (
                        platform[1].colliderect(p2[1]) and
                        p2[1] != platform[1]
                            ):
                        if platform[4] == 0 and switch == -1:
                            platform[1].left = p2[1].right
                            switch *= -1
                            separator = 1

                        if platform[4] == 0 and switch == 1 and separator == 0:
                            platform[1].right = p2[1].left
                            switch = -1

                        separator = 0

                if platform[4] == 0:
                    platform[1].x = platform[1].x + (platform[3] * switch)

                    if player.get_rect().bottom == platform[1].top:
                        player.get_rect().x = player.get_rect().x
                        + (platform[3] * switch)

                    if platform[4] == 1:
                        platform[1].y = platform[1].y + (platform[3] * switch)

            GAME_SURFACE.blit(platform[0], platform[1])
            # Dibujar monedas
            for coin in LVLS[indexLvl]["scenes"][indexScene]["coins"]:
                GAME_SURFACE.blit(coin[0], coin[1])
            # Dibujar agujas
            for needle in LVLS[indexLvl]["scenes"][indexScene]["needles"]:
                GAME_SURFACE.blit(needle[0], needle[1])

            # Dibujar accesorios si hay
            cosmeticos = LVLS[indexLvl]["scenes"][indexScene]["cosmetics"]
            if len(cosmeticos) > 0:
                for cosmetic in cosmeticos:
                    GAME_SURFACE.blit(cosmetic[0], cosmetic[1])
        # Dibujar jugador
        if player.get_rect().x > GAME_WIDTH - 100:
            indexScene += 1
            player.get_rect().x = 0
            player.get_rect().y = 700

        if player.get_rect().y > GAME_HEIGHT:
            player.set_lifes(player.get_lifes()-1)
            player.get_rect().x = 0
            player.get_rect().y = 0
            indexScene = 0
            player.change_skin(player.frames[2],
                               "assets/images/player1Recto.png")

        player.draw(GAME_SURFACE)
        if player.get_lifes() <= 0:
            GAME_SURFACE.blit(LOOSER_SC, (0, 0))
            looser_screen = True
        else:
            looser_screen = False

    screen.blit(scaled_surface, (x, y))
    # vertical lines
    pygame.draw.line(screen, (0, 0, 0), (0, 860), (1648, 860), 2)
    pygame.draw.line(screen, (0, 0, 0), (412, 0), (412, 928), 2)
    pygame.draw.line(screen, (0, 0, 0), (815, 0), (820, 928), 2)
    pygame.draw.line(screen, (0, 0, 0), (1370, 0), (1370, 928), 2)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()



