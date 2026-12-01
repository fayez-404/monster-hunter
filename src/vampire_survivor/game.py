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
        self.collision_sprites = pygame.sprite.Group()
        self.setup()
        
        

    def setup(self):
        map = load_pygame(join("data","maps","world.tmx"))
        
        for obj in map.get_layer_by_name("Collisions"):
            CollisionSprite(pygame.surface.Surface((obj.width,obj.height)),(obj.x,obj.y), self.collision_sprites)
        
        for x,y,image in map.get_layer_by_name("Ground").tiles():
            Sprite(image,(x*TILE_SIZE,y*TILE_SIZE),self.all_sprites)
        
        for obj in map.get_layer_by_name("Objects"):
            CollisionSprite(obj.image,(obj.x,obj.y), (self.all_sprites,self.collision_sprites))


        enemies_frames= {"bat":[],"blob":[],"skeleton":[]}
        enemies_names = list(enemies_frames.keys())
        for enemy in enemies_frames.keys():
            for folder_path , subfolders , frames in walk(join("images","enemies",enemy)):
                for frame in sorted(frames,key=lambda f:f.split(".")[0]):
                    enemies_frames[enemy].append(pygame.image.load(join(folder_path,frame)).convert_alpha())
        
        for obj in map.get_layer_by_name("Entities"):
            if(obj.name == "Player"):  
                self.player_sprite = Player(300,(obj.x,obj.y),self.player_surf,self.all_sprites,self.collision_sprites)
                self.gun = Gun(pygame.image.load(join("images","gun","gun.png")),self.player_sprite,self.all_sprites)
            elif (obj.name == "Enemy"):
                enemy_index = random.randint(0,len(enemies_names)-1)
                enemy_name = enemies_names[enemy_index]
                Enemy(enemies_frames[enemy_name],(obj.x,obj.y),300,self.player_sprite,self.all_sprites,self.collision_sprites)
        
    def start(self):
        running = True 
        while(running):
            dt = self.clock.tick()/1000
            for event in pygame.event.get() :
                if (event.type == pygame.QUIT):
                    running = False
            self.display_surface.fill("black")
            self.all_sprites.update(dt=dt)
            self.all_sprites.draw(self.player_sprite.rect.center)
            pygame.display.update()
        pygame.quit()