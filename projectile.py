import pygame

class Projectile(pygame.sprite.Sprite): 

    def __init__(self, player_x, player_y):
        super().__init__()
        self.image = pygame.image.load('assets/images/fireball.png')
        self.image = pygame.transform.scale(self.image, (50, 50))
        self.rect = self.image.get_rect()   
        self.rect.x = player_x
        self.rect.y = player_y

    def move(self):
        self.rect.x += 5