import pygame, random
from Seal import *
from Rod import *
from Fish import *
from BlueFish import *
from RedStrip import *

RED = (200, 0, 0)


class Game:
    Values = [10, 20, 30, 40, 50]
    stages = ['start', 'down', 'game', 'up', 'bonus']
    def __init__(self, screen):
        self.screen = screen
        self.fishes = [Fish(self.screen, i, Game.Values[i]) for i in range(5)]
        self.fish = random.choice(self.fishes)
        self.seal = Seal(screen)
        self.rod = Rod(screen)
        self.strip_rect = pygame.Rect(100, 570, 30, 20)
        self.strip_last = 0
        self.bluefish = BlueFish(self.screen)
        self.bluefish.bluefish_stop = True
        self.redstrip = RedStrip(self.screen)
        self.catch_fish = False
        self.points = 0
        self.font = pygame.font.Font(None, 40)
        self.stage = 'start'


    def new_game(self):
        self.fish = random.choice(self.fishes)
        self.fish.start()
        self.seal.serious()
        self.bluefish = BlueFish(self.screen)
        self.bluefish.bluefish_stop = True
        self.redstrip = RedStrip(self.screen)
        self.catch_fish = False

    def move_bluefish(self, go):
        if go:
            self.bluefish.bluefish_stop = False
        else:
            self.bluefish.bluefish_stop = True

    def draw1(self):
        if self.stage == 'start':
            self.self.serious()
            self.seal.draw()
            t = self.font.render(str(self.points), 1, (0, 0, 0))
            self.screen.blit(t, (20, 20))
            self.rod.draw()
    def draw(self):
        self.seal.draw()
        t = self.font.render(str(self.points), 1, (0, 0, 0))
        self.screen.blit(t, (20, 20))
        if self.catch_fish:
            self.rod.draw()
            self.fish.draw()
            self.fish.flip()
            if self.fish.rect.y > 310:
                self.fish.rect.y = self.fish.rect.y - 3
            else:
                self.points += 1
                self.catch_fish = False
                self.new_game()
            self.rod.up()
        else:
            self.seal.happy()
            self.rod.down()
            self.rod.draw()
        if self.rod.dropped:
            self.fish.draw()
            self.bluefish.draw()
            self.redstrip.move()
            self.redstrip.draw()
            self.bluefish.move()
            if self.bluefish.win(self.redstrip):
                self.catch_fish = True
                self.rod.dropped = False
                self.fish.up()
                
            if self.bluefish.lose(self.redstrip):
                self.rod.dropped = False
                self.new_game()
                self.rod.up()
