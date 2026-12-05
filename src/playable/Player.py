import pygame


class Player:
    def __init__(self, x, y, skin, name, speed):
        self.x = x
        self.y = y
        self.skin = pygame.image.load(skin).convert_alpha()
        self.name = name
        self.speed = speed

    def change_skin(self, new_skin):
        self.skin = pygame.image.load(new_skin).convert_alpha()

    def move(self, teclas, gravity, block):
        self.change_skin("assets/images/player1Recto.png")
        if teclas[pygame.K_LEFT]:
            if self.x >= 1:
                self.x -= self.speed
        if teclas[pygame.K_RIGHT]:
            if self.x <= 1848:
                self.x += self.speed
                self.change_skin("assets/images/player1.png")
        if teclas[pygame.K_UP] and not block:
            if self.y >= 530:
                self.y -= 100
        if teclas[pygame.K_DOWN]:
            if self.y <= 619:
                self.y += self.speed
        if gravity:
            if self.y <= 619:
                self.y += self.speed + 5
        return self.x, self.y

    def draw(self, ventana):
        skin = pygame.transform.scale(self.skin, (100, 100))
        ventana.blit(skin, (self.x, self.y))

    def change_position(self, x, y):
        self.x = x
        self.y = y



