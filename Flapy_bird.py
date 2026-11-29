import pygame
import random
from pygame.locals import *
pygame.init()
clock= pygame.time.Clock()
fps= 60
W= 864
H= 936
screen= pygame.display.set_mode((W,H))
pygame.display.set_caption("FLAPY BIRD!")
ground_scroll= 0
scroll_speed= 4
flying= False
game_over= False
pipe_gap= 150
pipe_frequency= 1500
score= 0
pass_pipe= False
font= pygame.font.SysFont("Times New Roman", 50)
last_pipe= pygame.time.get_ticks()-pipe_frequency
backround= pygame.image.load("Images\\Backround- Flapy bird.png")
ground= pygame.image.load("Images\\Ground- Flapy bird.png")
def draw_text(text,font,color,x,y):
    img= font.render(text,True,color)
    screen.blit(img,(x,y))
def reset_game():
    pipe_group.empty()
    flapy_bird.rect.x= 100
    flapy_bird.rect.y= int(H/2)
    score= 0
    return score
class Button():
    def __init__(self,x,y,image):
        self.image= image
        self.rect= self.image.get_rect()
        self.rect.topleft=(x,y)
    def draw(self):
        action= False
        pos= pygame.mouse.get_pos()
        if self.rect.collidepoint(pos):
            if pyagme.mouse.get_pressed()[0]== 1:
                action= True
        screen.blit(self.image,(self.rect.x, self.rect.y))
        return action
class Flapy(pygame.sprite.Sprite):
    def __init__(self,x,y):
        pygame.sprite.Sprite.__init__(self)
        self.images= []
        self.index= 0
        self.counter= 0
        for i in range(1,4):
            img= pygame.image.load(f"Images\\Bird {i}.png")
            self.images.append(img)
        self.image= self.images[self.index]
        self.rect= self.image.get_rect()
        self.rect.center= [x,y]
        self.velocity= 0
        self.click= False    
    def update(self):
        if flying== True:
            self.velocity+= 0.5
            if self.velocity>8:
                self.velocity= 8
            if self.rect.bottom<768:
                self.rect.y+= int(self.velocity)
        if game_over== False:
            if pygame.mouse.get_pressed()[0]==1 and self.click==False:
                self.click= True
                self.velocity=-10
            if pygame.mouse.get_pressed()[0]==0:
                self.click= False
            self.counter+=1
            flap_cool_down= 5
            if self.counter>flap_cool_down:
                self.counter= 0
                self.index+= 1
                if self.index>=len(self.images):
                    self.index= 0
            self.image= self.images[self.index]
            self.image= pygame.transform.rotate(self.images[self.index],self.velocity*-2)
        else:
            self.image= pygame.transform.rotate(self.images[self.index],-90)
class Pipe(pygame.sprite.Sprite):
    def __init__(self,x,y,position):
        pygame.sprite.Sprite.__init__(self)
        self.image= pygame.image.load("Images\\stick- Flapy bird.png")
        self.rect= self.image.get_rect()
        if position == 1:
            self.image= pygame.transform.flip(self.image, False, True)
            self.rect.bottomleft= [x,y-int(pipe_gap/2)]
        if position == -1:
            self.rect.topleft= [x,y+int(pipe_gap/2)]
    def update(self):
        self.rect.x-= scroll_speed
        if self.rect.right<0:
            self.kill()
pipe_group= pygame.sprite.Group()
Bird_group= pygame.sprite.Group()
flapy_bird= Flapy(100,int(H/2))
Bird_group.add(flapy_bird)
while True:
    clock.tick(fps)
    screen.blit(backround,(0,0))
    Bird_group.draw(screen)
    Bird_group.update()
    pipe_group.draw(screen)
    screen.blit(ground,(ground_scroll,768))
    if len(pipe_group)> 0:
        if Bird_group.sprites()[0].rect.left> pipe_group.sprites()[0].rect.left and Bird_group.sprites()[0].rect.right< pipe_group.sprites()[0].rect.right and pass_pipe==False:
            pass_pipe= True
        if pass_pipe== True:
            if Bird_group.sprites()[0].rect.left> pipe_group.sprites()[0].rect.right:
                score+=1
                pass_pipe= False
    draw_text(str(score),font,"blue",int(W/2),30)
    if pygame.sprite.groupcollide(Bird_group, pipe_group, False, False) or flapy_bird.rect.top< 0:
        game_over= True
    if flapy_bird.rect.bottom> 768:
        game_over= True
        flying= False
    if game_over== False and flying== True:
        timenow= pygame.time.get_ticks()
        if timenow-last_pipe > pipe_frequency:
            pipe_height= random.randint(-100,100)
            bottom_pipe= Pipe(W,int(H/2)+pipe_height,-1)
            top_pipe= Pipe(W,int(H/2)+pipe_height,1)
            pipe_group.add(bottom_pipe)
            pipe_group.add(top_pipe)
            last_pipe= timenow
        ground_scroll-= scroll_speed
        if abs(ground_scroll)> 35:
            ground_scroll=0
        pipe_group.update()
    for i in pygame.event.get():
        if i.type== pygame.QUIT:
            pygame.quit()
        if i.type== pygame.MOUSEBUTTONDOWN and flying== False and game_over== False:
            flying= True
    pygame.display.update()
