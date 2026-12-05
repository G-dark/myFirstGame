import pygame


class Background:
    def __init__(self, image_path, width, height):
        self.image = pygame.image.load(image_path).convert()
        self.image = pygame.transform.scale(self.image, (width, height))
        self.width = width
        self.height = height

    def change_background(self, new_image_path):
        self.image = pygame.image.load(new_image_path).convert()
        self.image = pygame.transform.scale(self.image,
                                            (self.width, self.height))

    def draw(self, ventana):
        ventana.blit(self.image, (0, 0))
