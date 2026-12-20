import pygame
import time
import random
from pygame.locals import*
pygame.init()
screen=pygame.display.set_mode((600,600))
class Bin(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image= pygame.image.load("Images\\bin.png")
        self.image= pygame.transform.scale(self.image,(40,60))
        self.rect= self.image.get_rect()
class Non_Recycle(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image= pygame.image.load("Images\\bagimg.png")
        self.image= pygame.transform.scale(self.image,(40,40))
        self.rect= self.image.get_rect()
class Recycle(pygame.sprite.Sprite):
    def __init__(self,img):
        super().__init__()
        self.image= pygame.image.load("Images\\"+img)
        self.image= pygame.transform.scale(self.image,(30,30))
        self.rect= self.image.get_rect()
images=["Box.png","pencil.png","paperimg.png"]
recycle_group= pygame.sprite.Group()
non_recycle_group= pygame.sprite.Group()
all_group= pygame.sprite.Group()
for i in range(20):
    item= Recycle(random.choice(images))
    item.rect.x= random.randint(0,600)
    item.rect.y= random.randint(0,600)
    recycle_group.add(item)
    all_group.add(item)
for i in range(15):
    item= Non_Recycle()
    item.rect.x= random.randint(0,600)
    item.rect.y= random.randint(0,600)
    non_recycle_group.add(item)
    all_group.add(item)
bin= Bin()
all_group.add(bin)
while True:
    for i in pygame.event.get():
        if i.type== pygame.QUIT:
            pygame.quit()
    all_group.draw(screen)
    pygame.display.update()
    