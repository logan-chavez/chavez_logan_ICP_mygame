# imports pygame
import pygame as pg
# allows us to access settings
from settings import *
# imports sprites
from pygame.sprite import Sprite
from utils import *

from os import path
from random import randint
vec = pg.math.Vector2

# It tells you when two objects collide
def collide_hit_rect(one, two):
    return one.hit_rect.colliderect(two.rect)

def collide_with_walls(sprite, group, dir):
    if dir == 'x':
        # checking if we collided with hitrects
        hits = pg.sprite.spritecollide(sprite, group, False, collide_hit_rect)
        if hits:
            # this line checks to see if we're to the left of the wall
            if hits[0].rect.centerx > sprite.hit_rect.centerx:
                # reposition the player (sprite) to the left side of the wall
                sprite.pos.x = hits[0].rect.left - sprite.hit_rect.width / 2
            if hits[0].rect.centerx < sprite.hit_rect.centerx:
                # reposition the player (sprite) to the right side of the wall
                sprite.pos.x = hits[0].rect.right + sprite.hit_rect.width / 2
            sprite.vel.x = 0
            sprite.hit_rect.centerx = sprite.pos.x
    if dir == 'y':
         # checking if we collided with hitrects
        hits = pg.sprite.spritecollide(sprite, group, False, collide_hit_rect)
        if hits:
            # this line checks to see if we're to the left of the wall
            if hits[0].rect.centery > sprite.hit_rect.centery:
                # reposition the player (sprite) to the left side of the wall
                sprite.pos.y = hits[0].rect.top - sprite.hit_rect.height / 2
            if hits[0].rect.centery < sprite.hit_rect.centery:
                # reposition the player (sprite) to the right side of the wall
                sprite.pos.y = hits[0].rect.bottom + sprite.hit_rect.height / 2
            sprite.vel.y = 0
            sprite.hit_rect.centery = sprite.pos.y

   

def collide_with_mobs(sprite, group, dir):
    if dir == 'x':
        hits = pg.sprite.spritecollide(sprite, group, False, collide_hit_rect)
        if hits:
            sprite.kill()
            
          
           

    if dir == 'y':
        hits = pg.sprite.spritecollide(sprite, group, False, collide_hit_rect)
        if hits:
            sprite.kill()

# adds a new class
class Player(Sprite):
    def __init__(self, game, x, y):
        # puts the player into all_sprites group
        self.groups = game.all_sprites
        Sprite.__init__(self, self.groups)
        self.game = game
        # makes the player the avatar from spritesheet
        self.spritesheet = Spritesheet(path.join(self.game.image_dir, "sprite_sheet.png"))
        self.load_images()
        self.image = pg.Surface((TILESIZE, TILESIZE))
        self.image = self.spritesheet.get_image(0,0,TILESIZE, TILESIZE)
        # self.image.fill(WHITE)
        self.rect = self.image.get_rect()
        self.hit_rect = PLAYER_HIT_RECT
        # makes the velocity zero when you collide
        self.vel = vec(0,0)
        self.pos = vec(x*TILESIZE,y*TILESIZE)
        self.last_update = 0
        self.current_frame = 0
        self.coins = 0
        self.dead = 0
        self.cofric = -0.1
        # self.jumping = False
        # self.vx, self.vy = 0,0
        # self.x = x*TILESIZE
        # self.y = y*TILESIZE
        # print("player initialized")
        # print(self.rect.x)
        # print(self.rect.y)

    def get_keys(self):
        # reset v to zero
        # listen for events specific to keys
        # change velocity based on which key is pressed
        self.vel = vec(0,0)
        keys = pg.key.get_pressed()
        # makes the player move through user input
        if keys[pg.K_LEFT] or keys[pg.K_a]:
            self.vel.x = PLAYER_SPEED
            # self.vx = -PLAYER_SPEED
        if keys[pg.K_RIGHT] or keys[pg.K_d]:
                    self.vel.x = -PLAYER_SPEED
                    # self.vx = PLAYER_SPEED
        if keys[pg.K_UP] or keys[pg.K_w]:
                    self.vel.y = PLAYER_SPEED
                    # self.vy = -PLAYER_SPEED
        if keys[pg.K_DOWN] or keys[pg.K_s]:
                    self.vel.y = -PLAYER_SPEED
        if keys[pg.K_SPACE]:
            self.fire()

        

            
            
        
                # check to see if player si moving diagonal
        # makes you move diagonal the same speed
        if self.vel.x != 0 and self.vel.y != 0:
            self.vel *= 0.7071
  

    def animate(self):
        # use the time element to get now
        now = pg.time.get_ticks()
        if now - self.last_update > 350:
            self.last_update = now
            self.current_frame = (self.current_frame + 1) % len(self.idle_frames)
            bottom = self.rect.bottom
            self.image = self.idle_frames[self.current_frame]
            self.rect = self.image.get_rect()
            self.rect.bottom = bottom
            self.image.set_colorkey(BLACK)
    # animates the player
    def load_images(self):
        self.idle_frames = [self.spritesheet.get_image(0,0,TILESIZE, TILESIZE),
                            self.spritesheet.get_image(TILESIZE,0,TILESIZE, TILESIZE)
                            ]
        # self.jump_frames = [self.spritesheet.get_image(0,0,TILESIZE, TILESIZE),
        #                     self.spritesheet.get_image(TILESIZE,0,TILESIZE, TILESIZE)

    # finds the current direction of the player
    def current_direction(self):
        self.direction = "none"
        if self.vel.x == PLAYER_SPEED:
            self.direction = "left"
        if self.vel.x == -PLAYER_SPEED:
            self.direction = "right"
        if self.vel.y == PLAYER_SPEED:
            self.direction = "up"
        if self.vel.y == -PLAYER_SPEED:
            self.direction = "down"


    def fire(self):
        # self.current_direction()
        if self.vel.x == PLAYER_SPEED and self.vel.y == PLAYER_SPEED:
            Bullet(self.game, self.pos.x, self.pos.y, TILESIZE/4, TILESIZE/4, -10, -10)
            self.game.pew_snd.play()
        elif self.vel.x == -PLAYER_SPEED and self.vel.y == PLAYER_SPEED:
            Bullet(self.game, self.pos.x, self.pos.y, TILESIZE/4, TILESIZE/4, 10, -10)
            self.game.pew_snd.play()
        elif self.vel.x == PLAYER_SPEED and self.vel.y == -PLAYER_SPEED:
            Bullet(self.game, self.pos.x, self.pos.y, TILESIZE/4, TILESIZE/4, -10, 10)
            self.game.pew_snd.play()
        elif self.vel.x == -PLAYER_SPEED and self.vel.y == -PLAYER_SPEED:
            Bullet(self.game, self.pos.x, self.pos.y, TILESIZE/4, TILESIZE/4, 10, 10)
            self.game.pew_snd.play()
        elif self.vel.x == PLAYER_SPEED:
            Bullet(self.game, self.pos.x, self.pos.y, TILESIZE/4, TILESIZE/4, -10, 0)
            self.game.pew_snd.play()

        elif self.vel.x == -PLAYER_SPEED:
            Bullet(self.game, self.pos.x, self.pos.y, TILESIZE/4, TILESIZE/4, 10, 0)
            self.game.pew_snd.play()

        elif self.vel.y == PLAYER_SPEED:
            Bullet(self.game, self.pos.x, self.pos.y, TILESIZE/4, TILESIZE/4, 0, -10)
            self.game.pew_snd.play()

        elif self.vel.y == -PLAYER_SPEED:
            Bullet(self.game, self.pos.x, self.pos.y, TILESIZE/4, TILESIZE/4, 0, 10)
            self.game.pew_snd.play()


    def dash(self):
        self.vel.x *= 2
        print("dashed")


            


    



    # makes it so the player keeps updating
    def update(self):
        self.acc = vec(0,0)
        # self.is_jumping()
        self.get_keys()
        keys = pg.key.get_pressed()
        self.current_direction()
        # if self.coins == 10:
        #         self.level += 1
        #         self.coins = 0


        hits = pg.sprite.spritecollide(self, self.game.all_coins, True,)               
        # updates game when picks up a coin
        if hits:
            # for i in range(10):
            #     Particle(self.game, hits[0].rect.x, hits[0].rect.y)
            self.coins += 1
            self.game.pickup_snd.play()
            self.game.score += 1
            # code stolen from Aaron D'sa
            Coin(self.game, randint(2, 30), randint(2, 22))
            

            

        
        self.animate()
        self.acc.x += self.vel.x * self.cofric
        self.acc.y += self.vel.y * self.cofric
        self.vel += self.acc
        # makes the collision with walls work
        self.rect.center = self.pos
        self.pos += self.vel * self.game.dt + 0.5 * self.acc
        self.hit_rect.centerx = self.pos.x
        collide_with_walls(self, self.game.all_walls, 'x')
        self.hit_rect.centery = self.pos.y
        collide_with_walls(self, self.game.all_walls, 'y')
        self.rect.center = self.hit_rect.center
        collide_with_mobs(self, self.game.all_mobs, 'y') 
        collide_with_mobs(self, self.game.all_mobs, 'x')
            # self.dead = 1
            # print("dead")
        
        g_hits = pg.sprite.spritecollide(self, self.game.all_mobs, True)
        if g_hits:
            self.game.playing = False
            self.game.score = 0
            


        
        #     self.jumping = False
        # self.rect.center = self.hit_rect.center
        
# adding a new class to create a projectile
class Bullet(Sprite):   
    def __init__(self, game, x, y, w, h, sx, sy):
        self.groups = game.all_sprites, game.all_bullets
        Sprite.__init__(self, self.groups)
        self.game = game
        self.image = pg.Surface((w,h))    
        self.image.set_colorkey(BLACK)
        self.rect = self.image.get_rect()
        self.radius = TILESIZE/4
        pg.draw.circle(self.image, RED, self.rect.center, self.radius)
        self.rect.x = x
        self.rect.y = y
        self.hit_rect = PLAYER_HIT_RECT
        self.vel_x = sx
        self.vel_y = sy
        self.fired = False
        # if the bullet leaves the map it gets killed
    def update(self):
        self.rect.x += self.vel_x
        self.rect.y += self.vel_y
        if self.rect.y < 0 or self.rect.y > HEIGHT:
            self.kill()
        if self.rect.x < 0 or self.rect.x > WIDTH:
            self.kill()
        if pg.sprite.spritecollide(self, self.game.all_mobs, True,):
            self.game.dead_snd.play()


        
            




    


class Wall(Sprite):
    def __init__(self, game, x, y):
        self.groups = game.all_sprites, game.all_walls
        Sprite.__init__(self, self.groups)
        self.game = game
        self.image = pg.Surface((TILESIZE, TILESIZE))
        self.rect = self.image.get_rect()
        self.spritesheet = Spritesheet(path.join(self.game.image_dir, "sprite_sheet.png"))
        # self.load_images()
        self.image = self.spritesheet.get_image(0, 2*TILESIZE, TILESIZE, TILESIZE)
        self.vx, self.vy = 0,0
        self.x = x*TILESIZE
        self.y = y*TILESIZE
        self.rect.x = self.x
        self.rect.y = self.y
    def update(self):
        pg.sprite.spritecollide(self, self.game.all_bullets, True,)
        # print("wall initialized")
        # print(self.rect.x)
        # print(self.rect.y)
# adds a particle class
# class Particle(Sprite):
#     def __init__(self, game, x, y):
#         self.groups = game.all_sprites, game.all_particles
#         Sprite.__init__(self, self.groups)
#         self.game = game
#         self.image = pg.Surface((TILESIZE/8, TILESIZE/8))
#         # makes the particles white
#         self.image.fill(WHITE)
#         self.rect = self.image.get_rect()
#         # sets position and speed
#         self.vx, self.vy = 0,0
#         self.x = x
#         self.y = y
#         self.speed = 25
#         self.rect.x = self.x
#         self.rect.y = self.y
#         self.countdown = Timer()
#         self.countdown.event_time = floor(pg.time.get_ticks()/1000)
#         # print("wall initialized")
#         print(self.rect.x)
#         print(self.rect.y)
#         print(str(len(self.game.all_particles)))

 
#         # adds a kill countdown for particles

#         self.rect.x += self.speed*randint(-5,5)
#         self.rect.y += self.speed*randint(-5,5)
#         if self.get_delta() > 2:
#             self.kill

    


# # adds a coin sprite
class Coin(Sprite):
    def __init__(self, game, x, y):
        self.groups = game.all_sprites, game.all_coins
        Sprite.__init__(self, self.groups)
        self.game = game
        self.image = pg.Surface((TILESIZE, TILESIZE))
        pg.draw.circle(self.image, (YELLOW), (16, 16), 16)
        self.rect = self.image.get_rect()
        self.image.set_colorkey(BLACK)
        self.x = x*TILESIZE
        self.y = y*TILESIZE
        self.rect.x = self.x
        self.rect.y = self.y
        self.hit_rect = PLAYER_HIT_RECT
        # print(x, y)
       
         

class Greenup(Sprite):
    def __init__(self, game, x, y):
        self.groups = game.all_sprites, game.all_greenups
        Sprite.__init__(self, self.groups)
        self.game = game
        self.image = pg.Surface((TILESIZE, TILESIZE))
        pg.draw.circle(self.image, (GREEN), (16, 16), 16)
        self.rect = self.image.get_rect()
        self.image.set_colorkey(BLACK)
        self.x = x*TILESIZE
        self.y = y*TILESIZE
        self.rect.x = self.x
        self.rect.y = self.y


class Mob(Sprite):
    def __init__(self, game, x, y):
        self.groups = game.all_sprites, game.all_mobs
        Sprite.__init__(self, self.groups)
        self.game = game
        self.image = pg.Surface((TILESIZE, TILESIZE))
        # makes the mobs blue
        self.image.fill(BLUE)
        self.rect = self.image.get_rect()
        self.spritesheet = Spritesheet(path.join(self.game.image_dir, "sprite_sheet.png"))
        self.load_images()
        self.image = self.spritesheet.get_image(0, 0, TILESIZE, TILESIZE)
        # sets speed
        self.speed = 100
        self.vel = vec(0,0)
        self.pos = vec(x*TILESIZE,y*TILESIZE)
        self.x = x*TILESIZE
        self.y = y*TILESIZE
        self.rect.x = self.x
        self.rect.y = self.y
        self.dir = "none"
        self.last_update = 0
        self.current_frame = 0
        self.hit_rect = MOB_HIT_RECT
        # print("mob initialized")
        # print(self.rect.x)
        # print(self.rect.y)
        self.last_update = 0
        self.current_frame = 0


    # animates the mob
    def animate(self):
        # use the time element to get now
        now = pg.time.get_ticks()
        # updates the player every 350 miliseconds
        if now - self.last_update > 350:
            self.last_update = now
            self.current_frame = (self.current_frame + 1) % len(self.idle_frames)
            bottom = self.rect.bottom
            self.image = self.idle_frames[self.current_frame]
            self.rect = self.image.get_rect()
            self.rect.bottom = bottom
            self.image.set_colorkey(BLACK)
    # loads the image into the mob
    def load_images(self):
        self.idle_frames = [self.spritesheet.get_image(0,TILESIZE,TILESIZE, TILESIZE),
                            self.spritesheet.get_image(TILESIZE,TILESIZE,TILESIZE, TILESIZE)
                            ]
        # self.jump_frames = [self.spritesheet.get_image(0,TILESIZE,TILESIZE, TILESIZE),
        #                     self.spritesheet.get_image(TILESIZE,TILESIZE,TILESIZE, TILESIZE)
        


    # uses autocomplete by creating a chase method using pos vectors and obj as a parameter
    def chase(self, obj):
        if self.pos.x < obj.pos.x:
            self.vel.x = self.speed
            self.dir = "right"
        elif self.pos.x > obj.pos.x:
            self.vel.x = -self.speed
            self.dir = "left"
        else:
            self.vel.x = 0

        if self.pos.y < obj.pos.y:
            self.vel.y = self.speed
        elif self.pos.y > obj.pos.y:
            self.vel.y = -self.speed
        else:
            self.vel.y = 0
                            


    def update(self):
        # thanks pygame
        self.animate()
        self.chase(self.game.player)
        if self.rect.right > WIDTH or self.rect.left < 0:
              self.speed *= -1
              self.y += TILESIZE
        # makes the collision with walls work
        self.rect.center = self.pos
        self.pos += self.vel * self.game.dt
        self.hit_rect.centerx = self.pos.x
        collide_with_walls(self, self.game.all_walls, 'x')
        self.hit_rect.centery = self.pos.y
        collide_with_walls(self, self.game.all_walls, 'y')
        self.rect.center = self.hit_rect.center
        
            
        # sets the speed
        # self.x += self.vx * self.game.dt * self.speed
        # self.rect.x = self.x
        # self.y += self.vy * self.game.dt * self.speed
        # self.rect.y = self.y


        
