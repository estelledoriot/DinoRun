"""Jeu Dino run
    - fait sauter le dinosaure en appuyant sur la flèche du haut
    - si le dinosaure touche un cactus alors le jeu est fini
    - appuie sur la flèche du bas pour faire se baisser le dinosaure
    - évite les oiseaux
"""

import pygame

from game import Game, Stage


class DinoRun:
    """Jeu"""

    def __init__(self) -> None:
        pygame.init()

        # fenêtre
        self.width: int = 1080
        self.height: int = 720
        self.screen: pygame.Surface = pygame.display.set_mode(
            (self.width, self.height)
        )
        pygame.display.set_caption("Dino run")
        pygame.display.set_icon(pygame.image.load("images/dino/idle_Jump.png"))

        # état
        self.game: Game = Game(self.width, self.height)
        self.clock: pygame.time.Clock = pygame.time.Clock()

    def run(self) -> None:
        """Lance le jeu"""
        while True:
            if self.game.stage == Stage.TERMINATE:
                self.game = Game(self.width, self.height)

            if self.game.stage == Stage.RUNNING:
                self.game.run_game()
                self.game.draw_game(self.screen)

            if self.game.stage == Stage.END:
                self.game.run_end()
                self.game.draw_end(self.screen)

            # quitter
            for evenement in pygame.event.get():
                if evenement.type == pygame.QUIT:
                    return

            pygame.display.flip()
            self.clock.tick(60)


if __name__ == "__main__":
    jeu = DinoRun()
    jeu.run()
    pygame.quit()
