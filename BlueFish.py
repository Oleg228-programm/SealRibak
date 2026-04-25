import pygame

class BlueFish:
    def __init__(self,screen):
        self.screen = screen
        self.image = pygame.image.load('images/bluefish.png')
        self.rect = self.image.get_rect(x=200, y=570)
        self.last = 0
        self._bluefish_stop = True

    def move(self):
        if not self.bluefish_stop:
            now = pygame.time.get_ticks()
            if now - self.last > 300:
                self.last = now
                if self.rect.x < 500: self.rect.x += 15
        self.screen.blit(self.image, self.rect)
    def win(self, strip):
        if self.rect.x >= 500 and strip.width < 440:
            return True

    @property
    def bluefish_stop(self):
        return self._bluefish_stop

    @bluefish_stop.setter
    def bluefish_stop(self, value):
        self._bluefish_stop = value
        
    def lose(self, strip):
        return self.rect.right < strip.rect.right

    def draw(self):
        self.screen.blit(self.image, self.rect)