from vampire_survivor.settings import * 
class Player(pygame.sprite.Sprite):
    def __init__(self,speed,pos,surf,groups,collision_sprites):
        super().__init__(groups)    
        self.direction = pygame.Vector2()
        self.image = surf 
        self.rect = self.image.get_frect(center=pos)
        self.hitbox = self.rect.inflate(-55,-90)
        self.speed = speed
        self.state,self.frame_index = 'down',0
        self.collision_sprites = collision_sprites 
        self.setup_animation_frames()

    def setup_animation_frames(self):
        self.frames = {'left':[],'right':[],'down':[],'up':[]}
        for state in self.frames.keys():
            for folder_path,sub_folders,frames in walk(join("images","player",state)):
                for frame in sorted(frames,key=lambda name : int(name.split('.')[0])):
                    self.frames[state].append(pygame.image.load(join(folder_path,frame)))

    def animation(self,dt):

        if self.direction.x != 0 : self.state = 'right' if self.direction.x >0 else 'left'
        if self.direction.y != 0 : self.state = 'down' if self.direction.y >0 else 'up'
        self.frame_index += 7*dt if self.direction.magnitude() >0 else 0
        self.image = self.frames[self.state][int(self.frame_index) % len(self.frames[self.state])]
    
    def collision(self,direction):
        for collision_sprite in self.collision_sprites :
            if collision_sprite.rect.colliderect(self.hitbox):
                if direction == 'H' :
                    if self.direction.x > 0 :
                        self.hitbox.right = collision_sprite.rect.left
                    else :
                        self.hitbox.left = collision_sprite.rect.right
                else :
                    if self.direction.y > 0 :
                        self.hitbox.bottom = collision_sprite.rect.top
                    else :
                        self.hitbox.top = collision_sprite.rect.bottom
                
                self.rect.center = self.hitbox.center

    def input(self):
        keys = pygame.key.get_pressed()
        self.direction.x = (keys[pygame.K_RIGHT] or keys[pygame.K_d]) - (keys[pygame.K_LEFT] or keys[pygame.K_a])
        self.direction.y = (keys[pygame.K_DOWN]  or keys[pygame.K_s]) - (keys[pygame.K_UP]  or keys[pygame.K_w])
        self.direction = self.direction.normalize() if self.direction.magnitude() > 0 else self.direction

    def move(self,dt):
        self.rect.centerx += self.direction.x*self.speed*dt
        self.hitbox.centerx = self.rect.centerx
        self.collision("H")
        self.rect.centery += self.direction.y*self.speed*dt
        self.hitbox.centery = self.rect.centery
        self.collision("V")
        self.animation(dt)

    
    def update(self,dt):
        self.input()
        self.move(dt)
        
        