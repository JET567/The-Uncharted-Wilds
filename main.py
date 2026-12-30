######## Imports########
import pygame
from game_running import GameRunning


######## Setup ########
pygame.init()
screen = pygame.display.set_mode((1000, 1000))
screen.fill((0, 0, 0))
clock = pygame.time.Clock()

running_game = GameRunning(level="village")
game_state = "game_running"

running = True

while running:
    if game_state == "game_running":
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        screen.fill((0, 0, 0))
        running_game.update()
        running_game.draw(screen)
        pygame.display.flip()
        clock.tick(60)
    else:
        pass

pygame.quit()   