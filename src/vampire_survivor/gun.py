from vampire_survivor.settings import *
from math import atan2,degrees

class Gun(pygame.sprite.Sprite):
    def __init__(self,surf,player,groups,bullet_sprites):
        self.player = player 
        self.direction = pygame.Vector2(1,0)
        self.distance = 140
        self.bullet_surf = pygame.image.load(join("images","gun","bullet.png")).convert_alpha()
        self.bullet_sprites = bullet_sprites
        self.can_shoot = True
        self.cooldown_shoot = 100
        self.last_shoot_time = 0
        super().__init__(groups)
        self.surf = surf 
        self.image = self.surf 
        self.rect = self.image.get_frect(center=self.player.rect.center + self.direction * self.distance)
        self.shoot_sound = pygame.Sound(join("audio","shoot.wav"))

    def shoot_time(self):
        if not self.can_shoot:
            if (pygame.time.get_ticks() - self.last_shoot_time >= self.cooldown_shoot ):
                self.can_shoot = True

    def input(self):
        buttons = pygame.mouse.get_pressed()
        self.shoot_time()
        if buttons[0]:
            if self.can_shoot :
                Bullet(self.bullet_surf,
                       self.rect.center + 65 * self.direction,
                       self.direction,self.groups(),self.bullet_sprites)
                self.shoot_sound.play()
               
                self.can_shoot =False
                self.last_shoot_time = pygame.time.get_ticks()


    def update_direction(self):
        mouse_pos = pygame.Vector2(pygame.mouse.get_pos())
        player_pos = pygame.Vector2(WINDOW_WIDTH/2,WINDOW_HEIGHT/2)
        self.direction = (mouse_pos-player_pos).normalize()
        angle = degrees(atan2(self.direction.x,self.direction.y))-90
        if(self.direction.x >= 0):
            self.image = pygame.transform.rotozoom(self.surf,angle,1)
        else :
            self.image = pygame.transform.rotozoom(self.surf,abs(angle),1)
            self.image = pygame.transform.flip(self.image,False,True)

    def update(self,dt):
        self.update_direction()
        self.input()
        self.rect = self.image.get_frect(center=self.player.rect.center + self.direction * self.distance)


class Bullet(pygame.sprite.Sprite):
    def __init__(self,surf,pos,direction,*groups):
        super().__init__(*groups)
        self.image = surf 
        self.direction = direction 
        self.rect = surf.get_frect(center=pos).scale_by(0.2)
        self.created = pygame.time.get_ticks()
        self.life_time = 2000

    def update(self,dt):
        if (pygame.time.get_ticks() - self.created >=2000):
            self.kill()
        self.rect.center += 500*dt*self.direction
