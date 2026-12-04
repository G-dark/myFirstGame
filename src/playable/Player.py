import pygame


class Player:
    def __init__(self, x, y, skin, name, speed):
        self.x = x
        self.y = y
        self.skin = skin
        self.name = name
        self.speed = speed

    def move(self, teclas, gravity, block):
        if teclas[pygame.K_LEFT]:
            if self.x >= 1:
                self.x -= self.speed
        if teclas[pygame.K_RIGHT]:
            if self.x <= 800:
                self.x += self.speed
        if teclas[pygame.K_UP] and not block:
            if self.y >= 520:
                self.y -= 100
        if teclas[pygame.K_DOWN]:
            if self.y <= 520:
                self.y += self.speed
        if gravity:
            if self.y <= 520:
                self.y += self.speed + 5

    def draw(self, ventana):
        skin = pygame.image.load(self.skin)
        skin = pygame.transform.scale(skin, (50, 50))
        ventana.blit(skin, (self.x, self.y))
