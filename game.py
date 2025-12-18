import pygame

from constants import *
from enemy import Enemy
from player import Player

class Game: 

    def __init__(self):
        # créer la fenêtre du jeu 
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Mon Premier Jeu")

        # importer l'image d'arrière plan
        self.background_image = pygame.image.load('assets/images/background_omori_2.png')
        self.background_image = pygame.transform.scale(self.background_image, (SCREEN_WIDTH, SCREEN_HEIGHT)) # j'écrase l'image pour la redimensionner 
        
        # créer le joueur
        self.player = Player()

        # creer le groupe avec les ennemies
        self.all_ennemies = pygame.sprite.Group()
        self.all_ennemies.add(Enemy())
        self.all_ennemies.add(Enemy())
        self.all_ennemies.add(Enemy())
        

        # créer un score
        self.score = 0
        self.font = pygame.font.Font(None, 30)


        # maintenir allumé la fenêtre du jeu
        self.running = True

    def colision(self):         
        # verifier si un projectile touche un ennemi
        if pygame.sprite.groupcollide(self.player.all_projectiles, self.all_ennemies, True, True ):
            print("un ennemie a été touché")
            self.score += 1000
            self.all_ennemies.add(Enemy())

        # verifier si un ennemie touche le joueur
        if pygame.sprite.spritecollide(self.player, self.all_ennemies, True):
            self.running = False
            print("game over")

    def keyboard(self):
        keys = pygame.key.get_pressed()
        moved = False

        if keys[pygame.K_RIGHT]:
            self.player.move_right()
            moved = True
        elif keys[pygame.K_LEFT]:
            self.player.move_left()
            moved = True
        elif keys[pygame.K_UP]:
            self.player.move_up()
            moved = True
        elif keys[pygame.K_DOWN]:
            self.player.move_down()
            moved = True

        if not moved:
            self.player.stop_moving()


    def run(self):
        clock = pygame.time.Clock() # initialiser une horloge
        while self.running:

            self.colision()

            # deplacer tout les projectiles
            for projectile in self.player.all_projectiles:
                projectile.move()

            # deplacer tout les ennemies
            for enemy in self.all_ennemies:
                enemy.move()

            clock.tick(120) # 120 fps 
            self.keyboard()
            # afficher les éléments du jeu 
            self.screen.blit(self.background_image, (0, 0))

            # dessiner le score
            score_text = self.font.render(f"Score: {self.score}", True, (255, 255, 255))
            self.screen.blit(score_text, (10, 10))
            self.all_ennemies.draw(self.screen)
            self.player.all_projectiles.draw(self.screen)
            self.screen.blit(self.player.image, self.player.rect)
            pygame.display.flip() # actualiser l'écran

            # on parcourt tous les evenements
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        self.player.launch_projectile()
                if event.type == pygame.QUIT:                       
                    print("fermeture du jeu")
                    self.running = False
                    pygame.quit()