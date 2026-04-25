import pygame

RED = (255, 0, 0)

class RedStrip:
    def __init__(self, screen):
        self.rect = pygame.Rect(100, 570, 30, 20)
        self.last = 0
        self.width = self.rect.width
        self.screen = screen
    def move(self):
        now = pygame.time.get_ticks()
        if now - self.last > 600:
            self.last = now
            if self.rect.width < 440: self.rect.width += 20
            self.winth = self.rect.width
            self.draw()
    def draw(self):   
        pygame.draw.rect(self.screen, RED, self.rect, 0)
