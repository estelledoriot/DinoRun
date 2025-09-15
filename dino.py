"""
classe Bear
"""

import pygame


class Dino(pygame.sprite.Sprite):
    """Personnage du jeu
    Peut sauter
    start_center: position initiale du personnage (centre)
    ratio: facteur de redimensionnement de l'image
    """

    def __init__(self, start_midbottom: tuple[int, int], ratio: float) -> None:
        super().__init__()

        # images
        self.images: list[pygame.Surface] = [
            pygame.image.load("images/dino/idle_Jump.png").convert_alpha()
            for i in range(1, 4)
        ]
        for i, image in enumerate(self.images):
            self.images[i] = pygame.transform.scale_by(image, ratio)
        self.image: pygame.Surface = self.images[0]

        # rectangle
        self.rect: pygame.Rect = self.image.get_rect(midbottom=start_midbottom)

        # costumes
        self.image_number: float = 0

    def change_costume(self) -> None:
        """Change le costume du personnage"""
        self.image = self.images[int(self.image_number) % 3]

    def update(self) -> None:
        """Déplacement du personnage suivant les touches pressées"""
        largeur, _ = pygame.display.get_window_size()
        pygame.sprite.Sprite.update(self)

        pressed = pygame.key.get_pressed()
        if pressed[pygame.K_RIGHT] and self.rect.right < largeur:
            self.image_number += 0.2
        elif pressed[pygame.K_LEFT] and self.rect.left > 0:
            self.image_number += 0.2

        self.change_costume()
