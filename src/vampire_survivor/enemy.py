from vampire_survivor.settings import * 
class Enemy(pygame.sprite.Sprite):
    def __init__(self,frames,pos,speed,player,groups,collision_sprites):
        self.frames = frames
        self.frame_index = 0 
        self.enemy_direction = pygame.Vector2()
        self.player = player
        self.speed = speed
        self.collision_sprites = collision_sprites
        self.death_time = 0 
        self.death_duration = 400
        
        super().__init__(groups)
        self.image = frames[self.frame_index] 
        self.rect = self.image.get_frect(center = pos)
        self.hitbox = self.rect.inflate(-20,-40)


    
    def animation(self,dt):
        self.frame_index += dt * 7
        self.image = self.frames[int(self.frame_index % len(self.frames))] 

    def update_direction(self):
        player_pos = pygame.Vector2(self.player.rect.center)
        enemy_pos = pygame.Vector2(self.rect.center)

        self.enemy_direction = (player_pos-enemy_pos).normalize() if (player_pos-enemy_pos).magnitude() !=0 else self.enemy_direction

    def collision(self,direction):
        for collision_sprite in self.collision_sprites :
            if collision_sprite.rect.colliderect(self.hitbox):
                if direction == 'H' :
                    if self.enemy_direction.x > 0 :
                        self.hitbox.right = collision_sprite.rect.left
                    else :
                        self.hitbox.left = collision_sprite.rect.right
                else :
                    if self.enemy_direction.y > 0 :
                        self.hitbox.bottom = collision_sprite.rect.top
                    else :
                        self.hitbox.top = collision_sprite.rect.bottom
                self.rect.center = self.hitbox.center
                
    def destroy(self):
        self.death_time = pygame.time.get_ticks()
        surf = pygame.mask.from_surface(self.frames[0]).to_surface()
        surf.set_colorkey("black")
        self.image = surf

    def death_timer(self):
        if (pygame.time.get_ticks() - self.death_time > self.death_duration):
            self.kill()

    def update(self,dt):
        if self.death_time == 0 :
            self.update_direction()
            self.animation(dt)
            self.hitbox.centerx += self.speed * self.enemy_direction.x * dt 
            self.collision("H")
            
            self.hitbox.centery += self.speed * self.enemy_direction.y * dt 
            self.collision("W")
            self.rect.center = self.hitbox.center
        else:
            self.death_timer()