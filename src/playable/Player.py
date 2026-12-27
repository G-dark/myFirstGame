
import pygame


class Player:

    def __init__(self, x, y, skin, name, speed, coins=0):

        self.image_path = skin
        self.skin = pygame.image.load(skin).convert_alpha()

        self.skin = pygame.transform.scale(self.skin, (100, 100))
        self.rect = self.skin.get_rect(topleft=(x, y))
        self.name = name
        self.speed = speed
        self._coins = coins
        self._lifes = 3

        self.cosmetic_on = False
        self.current_moto = []
        self.using_moto = False

        self.coyote_time = 100
        self.last_ground_time = 0

        # Física
        self.velocity_y = 0
        self.gravity = 0.6
        self.jump_force = -18

        self.on_ground = False

        self.frames = [
            pygame.image.load("assets/images/player1.png").convert_alpha(),
            pygame.image.load("assets/images/playerReverso.png")
            .convert_alpha(),
            pygame.image.load("assets/images/player1Recto.png")
            .convert_alpha(),
            pygame.image.load("assets/images/player1RectoReverso.png")
            .convert_alpha(),
            pygame.image.load("assets/images/player1RectoHerido.png")
            .convert_alpha(),
            pygame.image.load("assets/images/player1RectoReversoHerido.png")
            .convert_alpha(),
            pygame.image.load("assets/images/playerReversoHerido.png")
            .convert_alpha(),
            pygame.image.load("assets/images/player1Herido.png")
            .convert_alpha(),
            pygame.image.load("assets/images/moto1WithPlayer.png")
            .convert_alpha(),
            pygame.image.load("assets/images/moto1WithPlayerJumping.png")
            .convert_alpha()]
        self.last_update = pygame.time.get_ticks()

    def change_skin(self, new_skin, image_path):
        self.image_path = image_path
        self.skin = new_skin
        if (
            image_path == "assets/images/moto1WithPlayer.png"
            or image_path == "assets/images/moto1WithPlayerJumping.png"
                ):
            self.skin = pygame.transform.scale(self.skin, (160, 130))
        else:
            self.skin = pygame.transform.scale(self.skin, (100, 100))
        self.rect = self.skin.get_rect(topleft=(self.rect.x, self.rect.y))

    def jump(self):

        current_time = pygame.time.get_ticks()

        if self.on_ground or (
            current_time - self.last_ground_time < self.coyote_time
        ):
            self.velocity_y = self.jump_force
            self.on_ground = False
            self.last_ground_time = 0
            if self.image_path == "assets/images/moto1WithPlayer.png":
                self.change_skin(self.frames[9],
                                 "assets/images/moto1WithPlayerJumping.png")

    def update(self, keys, platforms, coins, needles, cosmetics, damage_sound,
               font, surface):
        # Movimiento horizontal
        dx = 0
        if (self.image_path == "assets/images/playerReverso.png"):
            self.change_skin(self.frames[3],
                             "assets/images/player1RectoReverso.png")
        elif (self.image_path == "assets/images/player1.png" or
              self.image_path == "assets/images/player1RectoHerido.png"):
            self.change_skin(self.frames[2], "assets/images/player1Recto.png")

        if (keys[pygame.K_LEFT] and self._lifes > 0):
            if (
                self.image_path != "assets/images/moto1WithPlayer.png"
                and
                self.image_path != "assets/images/moto1WithPlayerJumping.png"
                    ):
                self.change_skin(self.frames[1],
                                 "assets/images/playerReverso.png")
            dx = -self.speed

        if (
             keys[pygame.K_RIGHT] and self._lifes > 0
        ):
            if (
                self.image_path != "assets/images/moto1WithPlayer.png"
                and
                self.image_path != "assets/images/moto1WithPlayerJumping.png"
                    ):
                self.change_skin(self.frames[0], "assets/images/player1.png")
            dx = self.speed

        if keys[pygame.K_e] and self._lifes > 0 and self.cosmetic_on is True:
            self.cosmetic_on = False
            self.change_skin(self.frames[8],
                             "assets/images/moto1WithPlayer.png")
            cosmetics.remove(self.current_moto)
            self.using_moto = True

        if (
            keys[pygame.K_d] and self._lifes > 0
            and self.image_path == "assets/images/moto1WithPlayer.png"
        ):
            self.change_skin(self.frames[2], "assets/images/player1Recto.png")
            self.current_moto[1].x = self.rect.x
            self.current_moto[1].y = self.rect.y
            cosmetics.append(self.current_moto)
            self.using_moto = False

        self.rect.x += dx

        # Colisiones horizontales
        for platform in platforms:

            if self.rect.colliderect(platform[1]):

                if dx > 0:
                    self.rect.right = platform[1].left

                elif dx < 0:
                    self.rect.left = platform[1].right

        # Gravedad
        self.velocity_y += self.gravity

        # Limitar velocidad de caída
        self.velocity_y = min(self.velocity_y, 15)

        # Movimiento vertical
        self.rect.y += int(self.velocity_y)

        self.on_ground = False

        # Colisiones verticales
        for platform in platforms:

            if self.rect.colliderect(platform[1]):

                if self.velocity_y > 0:
                    # Cayendo: aterrizar sobre la plataforma
                    self.rect.bottom = platform[1].top
                    self.velocity_y = 0
                    self.on_ground = True

                elif self.velocity_y < 0:
                    # Subiendo: golpear la parte inferior
                    self.rect.top = platform[1].bottom
                    self.velocity_y = 0
        for coin in coins:
            if self.rect.colliderect(coin[1]):
                coins.remove(coin)
                self._coins += 1
        for needle in needles:
            if self.rect.colliderect(needle[1]):
                damage_sound.play()
                self._lifes -= 1
                if self.image_path == "assets/images/playerReverso.png":
                    self.change_skin(
                        self.frames[6],
                        "assets/images/playerReversoHerido.png")
                elif self.image_path == "assets/images/player1Recto.png":
                    self.change_skin(self.frames[4],
                                     "assets/images/player1RectoHerido.png")
                elif self.image_path == "assets/images/player1.png":
                    self.change_skin(
                                        self.frames[7],
                                        "assets/images/player1Herido.png")
                if self.velocity_y > 0:
                    # Cayendo: aterrizar sobre la plataforma
                    self.rect.bottom = needle[1].top - 80
                    self.rect.right = needle[1].right + 102
        for cosmetic in cosmetics:
            if self.rect.colliderect(cosmetic[1]):
                usarCosmetico = font.render("Equipar presiona e",
                                            True, (0, 0, 0))
                surface.blit(usarCosmetico, (cosmetic[1].x + 80,
                                             cosmetic[1].y - 65))
                self.current_moto = cosmetic
                self.cosmetic_on = True

        if self.on_ground:
            self.last_ground_time = pygame.time.get_ticks()
            if (
                self.image_path == "assets/images/moto1WithPlayerJumping.png"
            ):
                self.change_skin(self.frames[8],
                                 "assets/images/moto1WithPlayer.png")

    def get_rect(self):
        return self.rect

    def get_name(self):
        return self.name

    def get_coins(self):
        return self._coins

    def set_coins(self, coins):
        self._coins = coins

    def get_lifes(self):
        return self._lifes

    def set_lifes(self, lifes):
        self._lifes = lifes

    def draw(self, screen):

        screen.blit(self.skin, self.rect)
