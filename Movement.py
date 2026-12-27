import pygame
 
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
 
# initialize pygame
pygame.init()
x = 700
y = 500
size = (x,y)
screen_size = size


# create a window
screen = pygame.display.set_mode(screen_size)
pygame.display.set_caption("pygame Test")

class Square:
    speed = 10
    def __init__(self):
        self.size = 50
        self.xpos = (size[0]/2)-(self.size/2)
        self.ypos = (size[1]/2) - (self.size/2)
        self.hitbox = pygame.Rect(self.xpos,self.ypos,self.size,self.size)
    def draw(self):
        pygame.draw.rect(screen,RED,self.hitbox)
    def move(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.ypos -= Square.speed #This is how to use static variables
        if keys[pygame.K_a]:
            self.xpos -= Square.speed
        if keys[pygame.K_s]:
            self.ypos += Square.speed
        if keys[pygame.K_d]:
            self.xpos += Square.speed
        self.hitbox = pygame.Rect(self.xpos,self.ypos,self.size,self.size)

# clock is used to set a max fps
clock = pygame.time.Clock()

block = Square()
 
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        #This could work but it's not optimal for me
        # if event.type == pygame.KEYDOWN: 
        #     if event.key == pygame.K_w:
        #         block.move("w")
        #     if event.key == pygame.K_a:
        #         block.move("a")
        #     if event.key == pygame.K_s:
        #         block.move("s")
        #     if event.key == pygame.K_d:
        #         block.move("d")

     
    #clear the screen
    screen.fill(BLACK)
     
    # draw to the screen
    # YOUR CODE HERE
    block.draw()
    block.move()
 
    # flip() updates the screen to make our changes visible
    pygame.display.flip()
     
    # how many updates per second
    clock.tick(60)
 
pygame.quit()