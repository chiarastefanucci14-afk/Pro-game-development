import pygame
import random
pygame.init()
screen= pygame.display.set_mode([500,500])
clock= pygame.time.Clock()
class Pineapple(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("Images\\pineapple.webp")
        self.image = pygame.transform.scale(self.image, (100, 100))
        self.rect = self.image.get_rect()
        self.reset()                      
    def reset(self):
        self.rect.x = random.randint(0, 400)  
        self.rect.y = random.randint(-500, -100)
        self.speed = random.randint(2, 6)
    def update(self):
        self.rect.y += self.speed
        if self.rect.top > 500:
            self.reset()
class Basket(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("Images\\basket.webp") 
        self.image = pygame.transform.scale(self.image, (200, 200))   
        self.rect = self.image.get_rect()
        self.rect.bottom = 500                                 
    def update(self):
        mouse_x, mouse_y = pygame.mouse.get_pos()
        self.rect.centerx = mouse_x                               
player_group= pygame.sprite.Group()
basket_group = pygame.sprite.Group()
for i in range (5):
    player_group.add(Pineapple())
basket = Basket()
basket_group.add(basket)
score = 0                                 
font = pygame.font.SysFont("Times New Roman", 36)
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    player_group.update()
    basket_group.update()
    caught = pygame.sprite.spritecollide(basket, player_group, False)
    for fruit in caught:
        score += 1
        fruit.reset()                                   
    screen.fill("light blue")
    player_group.draw(screen)
    basket_group.draw(screen)
    text = font.render("Score: " + str(score), True, "black")   
    screen.blit(text, (10, 10))
    pygame.display.update()
    clock.tick(60)
pygame.quit()