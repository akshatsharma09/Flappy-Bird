import pygame as pg
import sys,time
from bird import Bird
from pipe import Pipe
pg.init()

class Game:
    def __init__(self):
        #setting window config
        pg.display.set_caption("Flappy Bird")
        icon=pg.image.load('images/birdup.png')
        pg.display.set_icon(icon)
        self.width = 600
        self.height=768
        self.scale_factor=1.5
        self.win=pg.display.set_mode((self.width,self.height))
        self.clock=pg.time.Clock()
        self.move_speed=250
        self.start_monitioring=False
        self.score=0
        self.font=pg.font.Font("images/font.ttf", 24)
        self.score_text=self.font.render("Score: 0 ", True, (255, 255, 255))
        self.score_text_rect=self.score_text.get_rect(center=(100, 30))
        self.bird=Bird(self.scale_factor)

        self.is_enter_pressed=False
        self.game_over=False
        self.pipes=[]
        self.pipe_generate_counter=71
        self.setUpBgAndGround()
        
        
        self.gameLoop()
    
    def gameLoop(self):
        last_time=time.time()
        while True:
            #calculating delta time
            new_time=time.time()
            dt=new_time-last_time
            last_time=new_time

            for event in pg.event.get():
                if event.type == pg.QUIT:
                    pg.quit()
                    sys.exit()
                if event.type==pg.KEYDOWN:
                    if event.key==pg.K_RETURN:
                        self.is_enter_pressed=True
                        self.bird.update_on=True
                    if event.key==pg.K_SPACE and self.is_enter_pressed:
                        self.bird.flap(dt)
                    if event.key == pg.K_r and self.game_over:
                        self.restartGame()

            self.updateEverything(dt)
            self.checkCollisions()
            self.checkScore()
            self.drawEverything()
            pg.display.update()
            self.clock.tick(60)
        
    def restartGame(self):
        self.is_enter_pressed = False
        self.game_over = False
        self.pipes = []
        self.pipe_generate_counter = 71
        self.start_monitioring = False
        self.score = 0
        self.score_text = self.font.render("Score: 0 ", True, (255, 255, 255))
        self.bird = Bird(self.scale_factor)
        self.setUpBgAndGround()

    def checkScore(self):
        if len(self.pipes)>0:
            if (self.bird.rect.left > self.pipes[0].rect_down.left and self.bird.rect.right < self.pipes[0].rect_down.right and not self.start_monitioring):
                self.start_monitioring=True
            if self.bird.rect.left > self.pipes[0].rect_down.right and self.start_monitioring:
                self.start_monitioring=False
                self.score += 1
                self.score_text=self.font.render(f"Score: {self.score}", True, (255,255,255))

    def checkCollisions(self):
        if len(self.pipes):
            if self.bird.rect.bottom>568:
                self.bird.update_on=False
                self.is_enter_pressed=False
                self.game_over = True
            if (self.bird.rect.colliderect(self.pipes[0].rect_down) or
            self.bird.rect.colliderect(self.pipes[0].rect_up)):
                self.is_enter_pressed=False
                self.game_over = True
                
    def updateEverything(self,dt):
        if self.is_enter_pressed:
            #moving the ground
            self.ground1_rect.x-=int(self.move_speed*dt)
            self.ground2_rect.x-=int(self.move_speed*dt)

            if self.ground1_rect.right<0:
                self.ground1_rect.x=self.ground2_rect.right
            if self.ground2_rect.right<0:
                self.ground2_rect.x=self.ground1_rect.right

            #generating pipes
            if self.pipe_generate_counter>70:
                self.pipes.append(Pipe(self.scale_factor,self.move_speed))
                self.pipe_generate_counter=0
                
            self.pipe_generate_counter+=1

            #moving the pipes
            for pipe in self.pipes:
                pipe.update(dt)
            
            #removing pipes if out of screen
            if len(self.pipes)!=0:
                if self.pipes[0].rect_up.right<0:
                    self.pipes.pop(0)
                  
            #moving the bird
        self.bird.update(dt)

    def drawEverything(self):
        self.win.blit(self.bg_img,(0,-300))
        for pipe in self.pipes:
            pipe.drawPipe(self.win)
        self.win.blit(self.ground1_img,self.ground1_rect)
        self.win.blit(self.ground2_img,self.ground2_rect)
        self.win.blit(self.bird.image,self.bird.rect)
        self.win.blit(self.score_text,self.score_text_rect)

        if not self.is_enter_pressed and not self.game_over:
            start_text = self.font.render("Press Enter to start", True, (0, 0, 0))
            start_rect = start_text.get_rect(center=(self.width // 2, self.height // 2))
            self.win.blit(start_text, start_rect)

        if self.game_over:
            over_text = self.font.render("Game Over", True, (255, 0, 0))
            over_rect = over_text.get_rect(center=(self.width // 2, self.height // 2 + 50))
            self.win.blit(over_text, over_rect)
            restart_text = self.font.render("Press R to Restart", True, (0, 0, 0))
            restart_rect = restart_text.get_rect(center=(self.width // 2, self.height // 2 + 100))
            self.win.blit(restart_text, restart_rect)

    def setUpBgAndGround(self):
        #loading images for bg and ground
        self.bg_img=pg.transform.scale_by(pg.image.load("images/bg.png").convert(),self.scale_factor)
        self.ground1_img=pg.transform.scale_by(pg.image.load("images/ground.png").convert(),self.scale_factor)
        self.ground2_img=pg.transform.scale_by(pg.image.load("images/ground.png").convert(),self.scale_factor)
        
        self.ground1_rect=self.ground1_img.get_rect()
        self.ground2_rect=self.ground2_img.get_rect()

        self.ground1_rect.x=0
        self.ground2_rect.x=self.ground1_rect.right
        self.ground1_rect.y=568
        self.ground2_rect.y=568

if __name__ == "__main__":
    game=Game()