import pygame


class Rod:
    img1 = 'images/rod.png'
    IMGS = [pygame.image.load(r'images\rod' + str(i) + '.png') for i in range(1, 10)]

    def __init__(self, screen):
        self.screen = screen
        self.image1 = pygame.image.load(Rod.img1)
        self.rect = self.image1.get_rect()
        self.rect.x = 660
        self.rect.y = 225
        self.n = 0
        self.last = 0
        self.dropped = False

    def down(self):
        if not(self.dropped):
            now = pygame.time.get_ticks()
            if now - self.last > 200:
                self.last = now
                self.image1 = Rod.IMGS[self.n]
                self.rect = self.image1.get_rect()
                self.rect.x = 660
                self.rect.y = 225
                if self.n < 8: self.n += 1
                else:
                    self.dropped = True
                    self.last = 0

    def up(self):
            now = pygame.time.get_ticks()
            if now - self.last >200:
                self.last = now
                self.image1 = Rod.IMGS[self.n]
                self.rect = self.image1.get_rect()
                self.rect.x = 660
                self.rect.y = 225
                if self.n > 0: self.n -= 1
                else:
                    self.dropped = False
                    self.last = 0


    def draw(self):
        self.screen.blit(self.image1, self.rect)
