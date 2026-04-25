import pygame

class Seal:
    img1 = 'images/tulen1.png'
    img2 = 'images/tulen2.png'
    def __init__(self, screen):
        self.screen = screen
        self.image1 = pygame.image.load(Seal.img1)
        self.rect = self.image1.get_rect()
        self.rect.centerx = 600
        self.rect.centery = 350

    def happy(self):
        self.image1 = pygame.image.load(Seal.img2)

    def serious(self):
        self.image1 = pygame.image.load(Seal.img1)

    def draw(self):
        self.screen.blit(self.image1, self.rect)
