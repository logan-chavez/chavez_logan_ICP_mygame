# This file was created by: Logan Chavez
# Code inspired by game dev Chris Bradfield who was inspired by Notch

import pygame as pg
from os import path
from sprites import *
from sprites import Player
from settings import *
from utils import *
import json
# Writing out some ideas
'''
Data types: boolean, JSON, strings, 
Input (events): Keyboard, Mouse, right click, voice, power button, 
eye tracking, camera, gyroscoping, electrostatic, location, volume

Process: cursor position, position of the player, score, enemy position, 
velocity, aim in FPS, 

Output: things are drawn, sounds: jump, power up, walking, haptics

GOALS: to collect coins, finish levels, finish quickly

RULES: have to stay within the map, if you hit mob you die

FEEDBACK: sound effect when you collect objects, sound effect when you shoot a projectile


FREEDOM: can move around (as long as your in the map), can shoot anywhere
'''



class Game:
    # initiate the game and characters
    def __init__ (self):
        pg.init()
        pg.mixer.init()
        # creates a screen
        self.screen = pg.display.set_mode((WIDTH, HEIGHT))
        # print("game initialized...")
        pg.display.set_caption(TITLE)
        # sets it so that we are running the game
        self.running = True
        self.playing = True
        # adds a clock
        self.clock = pg.time.Clock()
        # adds a high score
        self.high_score = 0
        self.score = 0
        self.level = 0
        self.best_times = {}
        pg.time.get_ticks()
        pg.mixer.music.set_volume(10)
        self.best_times = {}                 
        self.level_time = Timer          
        self.timer_level = None              
        self.scores_file = path.join(path.dirname(__file__), "high_scores.json")
        self.next_level = 'level1.txt'
        self.load_scores() 
        
        
        # pg.time.set_timer(pg.USEREVENT, 3000)
        
    # adds images, audio, and map

    def load_data(self, map):
        self.game_dir = path.dirname(__file__)
        self.game_save_file = path.join(self.game_dir, "highscore.txt")
        self.image_dir = path.join(self.game_dir, 'images')
        # sound handling
        self.snd_dir = path.join(self.game_dir, 'audio')
        self.pickup_snd = pg.mixer.Sound(path.join(self.snd_dir, "bell.wav"))
        self.pew_snd = pg.mixer.Sound(path.join(self.snd_dir, 'laserpew.ogg'))
        self.dead_snd = pg.mixer.Sound(path.join(self.snd_dir, 'fall.wav'))
        self.map = Map(path.join(self.game_dir, map))
        

        try:
            with open(self.game_save_file, 'x', encoding="utf-8") as file:
                file.write("hello world!")
            print("file created successfully!")
        except FileExistsError:
            print("File already exists")

        with open(self.game_save_file, 'r') as file:
            try:
                self.high_score = int(file.read())
            except:
                self.high_score = 0
                print("high score set to zero")    
    # def get_keys(self):
    #     self.level = 'level1.txt'

        


            
              
        


    def get_keys(self):
        # uses user input from keys to switch levels
        keys = pg.key.get_pressed()
        # press zero to return to home screen
        if keys[pg.K_0]:
            self.level = 0
            self.new()
        elif keys[pg.K_1]:
            self.level = 1
            self.new()
        elif keys[pg.K_2]:
            self.level = 2
            self.new()
        elif keys[pg.K_3]:
            self.level = 3
            self.new()
        elif keys[pg.K_4]:
            self.level = 4
            self.new()
        elif keys[pg.K_5]:
            self.level = 5
            self.new()
        elif keys[pg.K_6]:
            self.level = 6
            self.new()
        elif keys[pg.K_7]:
            self.level = 7
            self.new()
        elif keys[pg.K_8]:
            self.level = 8
            self.new()
        elif keys[pg.K_9]:
            self.level = 9
            self.new()
      
        
    
    def new(self):
        self.time = pg.time.get_ticks()
        if self.level == 0:
            self.load_data('level0.txt')
        if self.level == 1:
            self.load_data('level1.txt')
        if self.level == 2:
            self.load_data('level2.txt')
        if self.level == 3:
            self.load_data('level3.txt')
        if self.level == 4:
            self.load_data('level4.txt')
        if self.level == 5:
            self.load_data('level5.txt')
        if self.level == 6:
            self.load_data('level6.txt')
        if self.level == 7:
            self.load_data('level7.txt')
        if self.level == 8:
            self.load_data('level8.txt')
        if self.level == 9:
            self.load_data('level9.txt')
        
        
               
        self.all_sprites = pg.sprite.Group()
        self.all_walls = pg.sprite.Group()
        self.all_coins = pg.sprite.Group()
        self.all_mobs = pg.sprite.Group()
        self.all_particles = pg.sprite.Group()
        self.all_bullets = pg.sprite.Group()
        self.all_greenups = pg.sprite.Group()
        
        for row, tiles in enumerate(self.map.data):
            for col, tile, in enumerate(tiles):
                if tile == "1":
                    Wall(self, col, row)
                if tile == "C":
                    Coin(self, col, row)
                if tile == "M":
                    Mob(self, col, row)
                if tile == "G":
                    Greenup(self, col, row)
        for row, tiles in enumerate(self.map.data):
                for col, tile, in enumerate(tiles):
                    if tile == "P":
                        self.player = Player(self, col, row)
            
        pg.mixer.music.load(path.join(self.snd_dir, "one_0.mp3"))
        pg.mixer.music.play(loops=-1)
       
        if self.next_level != self.timer_level:
            self.level_time = Timer()
            self.timer_level = self.next_level




        



   
        
    def run(self):
        
        last_run_time = pg.time.get_ticks()
        interval = 3000

        self.playing = True
        while self.playing:
            self.dt = self.clock.tick(FPS) / 1000
            self.events()
            self.update()
            self.draw()
            self.get_keys()
            self.stopwatch = str((pg.time.get_ticks() - self.time) / 1000)
            self.draw_text(self.stopwatch, 24, RED, WIDTH/2, HEIGHT/3)
            pg.display.flip()
            if self.player.coins == 5:
                
                    
                                  
                self.score = 0
                self.level += 1
                self.player.coins = 0
                self.new()
            
            
            self.dt = self.clock.tick(FPS)/1000
            self.events()
            self.update()
            self.draw()
    
            if self.player.coins >= 5 and self.level == 1:
                # record the time for the level that was just finished
                elapsed = round(self.level_time.get_delta(), 2)
                # keep the fastest time, or record it on the first clear
                self.best_times[self.next_level] = min(
                    self.best_times.get(self.next_level, elapsed), elapsed)
                self.save_scores()
                self.next_level = 'level2.txt'
            if self.player.coins >= 5 and self.level == 2:
                # record the time for the level that was just finished
                elapsed = round(self.level_time.get_delta(), 2)
                # keep the fastest time, or record it on the first clear
                self.best_times[self.next_level] = min(
                    self.best_times.get(self.next_level, elapsed), elapsed)
                self.save_scores()
                self.next_level = 'level3.txt'
            if self.player.coins >= 5 and self.level == 3:
                # record the time for the level that was just finished
                elapsed = round(self.level_time.get_delta(), 2)
                # keep the fastest time, or record it on the first clear
                self.best_times[self.next_level] = min(
                    self.best_times.get(self.next_level, elapsed), elapsed)
                self.save_scores()
                self.next_level = 'level4.txt'
            if self.player.coins >= 5 and self.level == 4:
                # record the time for the level that was just finished
                elapsed = round(self.level_time.get_delta(), 2)
                # keep the fastest time, or record it on the first clear
                self.best_times[self.next_level] = min(
                    self.best_times.get(self.next_level, elapsed), elapsed)
                self.save_scores()
                self.next_level = 'level5.txt'
            if self.player.coins >= 5 and self.level == 5:
                # record the time for the level that was just finished
                elapsed = round(self.level_time.get_delta(), 2)
                # keep the fastest time, or record it on the first clear
                self.best_times[self.next_level] = min(
                    self.best_times.get(self.next_level, elapsed), elapsed)
                self.save_scores()
                self.next_level = 'level6.txt'
            if self.player.coins >= 5 and self.level == 6:
                # record the time for the level that was just finished
                elapsed = round(self.level_time.get_delta(), 2)
                # keep the fastest time, or record it on the first clear
                self.best_times[self.next_level] = min(
                    self.best_times.get(self.next_level, elapsed), elapsed)
                self.save_scores()
                self.next_level = 'level7.txt'
            if self.player.coins >= 5 and self.level == 7:
                # record the time for the level that was just finished
                elapsed = round(self.level_time.get_delta(), 2)
                # keep the fastest time, or record it on the first clear
                self.best_times[self.next_level] = min(
                    self.best_times.get(self.next_level, elapsed), elapsed)
                self.save_scores()
                self.next_level = 'level8.txt'
            if self.player.coins >= 5 and self.level == 8:
                # record the time for the level that was just finished
                elapsed = round(self.level_time.get_delta(), 2)
                # keep the fastest time, or record it on the first clear
                self.best_times[self.next_level] = min(
                    self.best_times.get(self.next_level, elapsed), elapsed)
                self.save_scores()
                self.next_level = 'level9.txt'
            if self.player.coins >= 5 and self.level == 9:
                # record the time for the level that was just finished
                elapsed = round(self.level_time.get_delta(), 2)
                # keep the fastest time, or record it on the first clear
                self.best_times[self.next_level] = min(
                    self.best_times.get(self.next_level, elapsed), elapsed)
                self.save_scores()
                self.next_level = 'end_screen.txt'
            

    
            
            # if self.player.dead == 1:
            #     self.level -= 1
            #     self.player.dead = 0
            #     self.new()
            
            # begin_time = pg.time.get_ticks()
            # if begin_time - last_run_time >= interval:
            #     self.new()
            #     last_run_time += 3000
            # pg.USEREVENT 
            # pg.time.set_timer(pg.USEREVENT, 3000) 
            
            
    def load_scores(self):
        try:
            with open(self.scores_file) as f:
                data = json.load(f)
            self.best_times = data.get("times", {})
        except (FileNotFoundError, json.JSONDecodeError):
            pass
    
    def save_scores(self):
        with open(self.scores_file, "w") as f:
            json.dump({"times": self.best_times}, f)
    
            
        # lets you close the tab when game ends
    def events(self):
            for event in pg.event.get():
                # joins and reads the highscore file
                if event.type == pg.QUIT:
                    # keeps the highest score
                    if self.score > self.high_score:
                        with open(path.join(self.game_dir, self.game_save_file), 'w') as file:
                            file.write(str(self.score))
                    if self.playing:
                        self.playing = False
                    self.running = False

        
    # adds text
    def draw_text(self, text, size, color, x, y):
        # function that draws text on screen
        font_name = pg.font.match_font('arial')
        font = pg.font.Font(font_name, size)
        text_surface = font.render(text, True, color)
        text_rect = text_surface.get_rect()
        text_rect.midtop = (x,y)
        self.screen.blit(text_surface, text_rect)
    # updates all the sprites
    

      
    def update(self):
        self.all_sprites.update()  
        
        
  
        
            
    
    # creates an output for the screen color
    def draw(self):
        # order matters because the first things are on the bottom because they are the 'first' to be drawn
        self.screen.fill(BGCOLOR)
        self.all_sprites.draw(self.screen)
        # adds the text to screen
        self.draw_text("Frames per second: " + str(floor(1/self.dt) ), 24, WHITE, WIDTH/2, HEIGHT/8)
        # self.draw_text("Coins: " + str(floor(self.player.coins) ), 24, WHITE, WIDTH/2, HEIGHT/7)
        self.draw_text("Score: " + str(floor(self.score) ), 24, WHITE, WIDTH/2, HEIGHT/5)
        self.draw_text("High Score: " + str(floor(self.high_score) ), 24, WHITE, WIDTH/2, HEIGHT/6)
        # draws the name of the level
        if self.level == 0:
            self.draw_text("Welcome to My Super Duper Awesome Game" , 48, WHITE, WIDTH/2, HEIGHT/3)
            self.draw_text("That Mogs Aaron D'sa: " , 48, WHITE, WIDTH/2, HEIGHT/3+48)

            self.draw_text("Use arrow keys to move and number keys to change levels" , 24, RED, WIDTH/2, HEIGHT/2)
        if self.level == 'level1.txt':
            self.draw_text("Level 1: " , 48, RED, WIDTH/2, HEIGHT/10)
        if self.level == 'level2.txt':
            self.draw_text("Level 2: " , 48, RED, WIDTH/2, HEIGHT/10)
        if self.level == 'level3.txt':
            self.draw_text("Level 3: " , 48, RED, WIDTH/2, HEIGHT/10)
        if self.level == 'level4.txt':
            self.draw_text("Level 4: " , 48, RED, WIDTH/2, HEIGHT/10)
        if self.level == 'level5.txt':
            self.draw_text("Level 5: " , 48, RED, WIDTH/2, HEIGHT/10)
        if self.level == 'level6.txt':
            self.draw_text("Level 6: " , 48, RED, WIDTH/2, HEIGHT/10)
        if self.level == 'level7.txt':
            self.draw_text("Level 7: " , 48, RED, WIDTH/2, HEIGHT/10)
        if self.level == 'level8.txt':
            self.draw_text("Level 8: " , 48, RED, WIDTH/2, HEIGHT/10)
        if self.level == 'level9.txt':
            self.draw_text("Level 9: " , 48, RED, WIDTH/2, HEIGHT/10)
        if self.level == 'end_screen.txt':
            self.draw_text("CONGRATULATIONS: ", 48, RED, WIDTH/2, HEIGHT/10)
        self.draw_text("Best time: " + str(round(self.best_times.get(self.next_level, 0), 2)), 24, WHITE, WIDTH/2, HEIGHT/4)
            
        pg.display.flip()

        
# if the file is named main you run the game
if __name__ == "__main__":
    g = Game()

    
# runs the game
while g.running:
    g.new()
    g.run()