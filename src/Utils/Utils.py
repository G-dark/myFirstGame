import pygame


class Cloner:

    def copy_scenes(obj):
        if isinstance(obj, pygame.Surface):
            return obj.copy()

        elif isinstance(obj, pygame.Rect):
            return obj.copy()

        elif isinstance(obj, dict):
            return {
                key: Cloner.copy_scenes(value)
                for key, value in obj.items()
            }

        elif isinstance(obj, list):
            return [Cloner.copy_scenes(item) for item in obj]

        elif isinstance(obj, tuple):
            return tuple(Cloner.copy_scenes(item) for item in obj)
        else:
            return obj


class Responsive:

    def responsive_button(screen, x, y, width, height):

        WIDTH, HEIGHT = screen.get_size()

        return pygame.Rect(
            int(WIDTH * x),
            int(HEIGHT * y),
            int(WIDTH * width),
            int(HEIGHT * height)
        )
