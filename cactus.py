"""
classe Cactus
"""

from random import randint

import pygame


class Cactus(pygame.sprite.Sprite):
    """Cactus qui avancent
    speed: vitesse de déplacement de l'objet
    """

    def __init__(self, speed: int, ratio: float) -> None:
        super().__init__()

        screen_width, screen_height = pygame.display.get_window_size()

        # images
        self.image: pygame.Surface = pygame.image.load(
            f"images/cactus/cactus_{randint(1, 4)}.png"
        ).convert_alpha()
        self.image = pygame.transform.scale_by(self.image, ratio)

        # rectangle
        self.rect: pygame.Rect = self.image.get_rect()
        self.rect.bottom = screen_height * 3 // 4
        self.rect.left = screen_width

        # vitesse
        self.speed: int = speed

    def update(self) -> None:
        """Fait avancer le personnage"""

        self.rect.x -= self.speed

        if self.rect.right < 0:
            self.kill()
