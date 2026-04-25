import pygame


class Fish:
    IMGS = [pygame.image.load('images/fish' + str(i) + '.png') for i in range(1, 6)]
    IMGS_UP = [pygame.image.load('images/fish' + str(i) + 'up.png') for i in range(1, 6)]
    MOUTH_COORD = [20, 47, 50, 50, 50]

    def __init__(self, screen, n_img, value):
        self.screen = screen
        self.n_img = n_img
        self.image = Fish.IMGS[n_img]
        self.rect = self.image.get_rect()
        self.rect.right = 760
        self.rect.y = 500
        self.nav = 'right'
        self.mouth_coord = Fish.MOUTH_COORD[n_img]

    def up(self):
        if self.nav == 'right':
            self.image = Fish.IMGS_UP[self.n_img]
            self.rect = self.image.get_rect()
            self.rect.x = 660 + self.mouth_coord
            self.rect.y = 520
            self.nav = 'up'
            self.last = pygame.time.get_ticks()

    def flip(self):
        now = pygame.time.get_ticks()
        if now - self.last > 200:
            self.last = now
            self.image = pygame.transform.flip(self.image, True, False)

    def start(self):
        self.image = Fish.IMGS[self.n_img]
        self.rect = self.image.get_rect()
        self.rect.right = 760
        self.rect.y = 500
        self.nav = 'right'

    def draw(self):
        self.screen.blit(self.image, self.rect)
