import pygame, sys
from Seal import *
from Rod import *
from Fish import *
from Game import *

FPS = 60

pygame.init()

screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
fon1 = pygame.image.load('images/fon1.jpg')


game = Game(screen)
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            game.move_bluefish(True)
        elif event.type == pygame.MOUSEBUTTONUP:
            game.move_bluefish(False)

    screen.blit(fon1, (0, 0))
    game.draw()
    pygame.display.update()
    clock.tick(FPS)
