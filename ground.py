"""
classe Ground
"""

import pygame


class Ground(pygame.sprite.Sprite):
    """sol qui avance
    speed: vitesse de déplacement du sol
    """

    def __init__(
        self,
        position: tuple[int, int],
        width: int,
        speed: int,
    ) -> None:
        super().__init__()

        # images
        self.image: pygame.Surface = pygame.image.load(
            "images/ground.png"
        ).convert_alpha()
        self.image = pygame.transform.scale_by(
            self.image, width / self.image.get_width()
        )

        # rectangle
        self.rect: pygame.Rect = self.image.get_rect(center=position)

        # vitesse
        self.speed: int = speed

    def update(self) -> None:
        """Fait avancer le personnage"""

        screen_width, _ = pygame.display.get_window_size()

        self.rect.x -= self.speed

        if self.rect.right < 0:
            self.rect.left = screen_width
