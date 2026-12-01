from vampire_survivor.settings import *
from vampire_survivor.player import Player
from vampire_survivor.sprites import *
from vampire_survivor.gun import Gun
from vampire_survivor.groups import AllSprites
from vampire_survivor.enemy import Enemy
import random
from pytmx.util_pygame import load_pygame
class Game():
    def __init__(self,window_title):
        pygame.init()
        self.clock = pygame.time.Clock()
        self.display_surface = pygame.display.set_mode((WINDOW_WIDTH,WINDOW_HEIGHT))
        self.window_title = window_title
        self.player_surf = pygame.image.load(join("images","player","down","0.png")).convert_alpha()
        self.all_sprites = AllSprites()
        self.enemies_sprites = pygame.sprite.Group()
        self.collision_sprites = pygame.sprite.Group()
        self.bullets_sprites = pygame.sprite.Group()
        self.enemy_event = pygame.event.custom_type()
        pygame.time.set_timer(self.enemy_event, 2000)
        self.spawn_positions = []
        self.setup()
        self.setup_images()
        self.game_music = pygame.Sound(join("audio","music.wav"))
        self.game_music.play(-1)
        self.impact = pygame.Sound(join("audio","impact.ogg"))
        self.running = True
        
        

    def setup_images(self):
        folders = list(walk(join("images","enemies")))[0][1]
        self.enemies_frames= {}
        for folder in folders:
            for folder_path , subfolders , frames in walk(join("images","enemies",folder)):
                self.enemies_frames[folder] = []
                for frame in sorted(frames,key=lambda f:f.split(".")[0]):
                    self.enemies_frames[folder].append(pygame.image.load(join(folder_path,frame)).convert_alpha())


    def setup(self):
        map = load_pygame(join("data","maps","world.tmx"))
        
        for obj in map.get_layer_by_name("Collisions"):
            CollisionSprite(pygame.surface.Surface((obj.width,obj.height)),(obj.x,obj.y), self.collision_sprites)
        
        for x,y,image in map.get_layer_by_name("Ground").tiles():
            Sprite(image,(x*TILE_SIZE,y*TILE_SIZE),self.all_sprites)
        
        for obj in map.get_layer_by_name("Objects"):
            CollisionSprite(obj.image,(obj.x,obj.y), (self.all_sprites,self.collision_sprites))
        
        for obj in map.get_layer_by_name("Entities"):
            if(obj.name == "Player"):  
                self.player_sprite = Player(300,(obj.x,obj.y),self.player_surf,self.all_sprites,self.collision_sprites)
                self.gun = Gun(pygame.image.load(join("images","gun","gun.png")),self.player_sprite,self.all_sprites,self.bullets_sprites)
        
        for obj in map.get_layer_by_name("Entities"):
            if (obj.name == "Enemy"):
                self.spawn_positions.append((obj.x,obj.y))

    def start(self):
        while(self.running):
            dt = self.clock.tick()/1000
            for event in pygame.event.get() :
                if (event.type == pygame.QUIT):
                    self.running = False
                if event.type == self.enemy_event :
                    Enemy(random.choice(list(self.enemies_frames.values())),random.choice(self.spawn_positions),300,self.player_sprite,(self.all_sprites,self.enemies_sprites),self.collision_sprites)
            self.display_surface.fill("black")
            self.all_sprites.update(dt=dt)
            self.collisions()
            self.player_collision()
            self.all_sprites.draw(self.player_sprite.rect.center)
            pygame.display.update()
        pygame.quit()

    def collisions(self):
        for enemy_sprite in self.enemies_sprites :
            if pygame.sprite.spritecollide(enemy_sprite,self.bullets_sprites,dokill=True):
                self.impact.play()
                enemy_sprite.destroy()

    def player_collision(self):
        for sprite in self.enemies_sprites :
            if self.player_sprite.hitbox.colliderect(sprite.hitbox):
                self.running = False