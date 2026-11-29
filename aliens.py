import pygame
import random
pygame.init()
W = 600
H = 600
screen = pygame.display.set_mode((W, H))
clock = pygame.time.Clock()  
bullet_speed = 10
max_bullets = 3
ship_speed = 5
red_bullets = [] 
ssw = 55
ssh = 40
red = pygame.Rect(400, 200, ssw, ssh) 
Alien_hit = pygame.USEREVENT + 2
class Alien(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("Images\\alien.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (50, 75))
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, 300)
        self.rect.y = random.randint(0, H - 75)
        self.speed_x = random.choice([-3, -2, 2, 3])
        self.speed_y = random.choice([-3, -2, 2, 3])
    def update(self):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y
        if self.rect.left < 0 or self.rect.right > W:
            self.speed_x *= -1  
        if self.rect.top < 0 or self.rect.bottom > H:
            self.speed_y *= -1  
        self.rect.clamp_ip(screen.get_rect())  
def draw(red, red_bullets, alien_group):
    screen.blit(space,(0, 0))
    alien_group.draw(screen)
    ship = pygame.image.load("Images\\space ship.jpg").convert_alpha()
    ship = pygame.transform.scale(ship, (100, 100))
    screen.blit(ship,red)
    ship_rect = ship.get_rect() 
    for bullet in red_bullets:
        pygame.draw.rect(screen, "red", bullet)
    pygame.display.update()
def move_bullets(red_bullets, alien_group):
    for bullet in red_bullets[:]:
        bullet.x -= bullet_speed
        hit_aliens = [alien for alien in alien_group if alien.rect.colliderect(bullet)]
        if hit_aliens:
            hit_aliens[0].kill() 
            red_bullets.remove(bullet)
            pygame.event.post(pygame.event.Event(Alien_hit))
        elif bullet.right < 0:
            red_bullets.remove(bullet)
alien_group = pygame.sprite.Group()
for _ in range(5):
    alien_group.add(Alien())
space = pygame.image.load("Images\\Space.png").convert()
space = pygame.transform.scale(space, (W, H))
while True:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RCTRL and len(red_bullets) < max_bullets:
                bullet = pygame.Rect(red.x, red.y + red.height // 2 - 2, 10, 5)
                red_bullets.append(bullet)
        if event.type == Alien_hit:
            pass  
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP] and red.top > 0:
        red.y -= ship_speed
    if keys[pygame.K_DOWN] and red.bottom < H:
        red.y += ship_speed
    if keys[pygame.K_LEFT] and red.left > 0:
        red.x -= ship_speed
    if keys[pygame.K_RIGHT] and red.right < W:
        red.x += ship_speed
 
    alien_group.update() 
    move_bullets(red_bullets, alien_group)
    draw(red, red_bullets, alien_group)