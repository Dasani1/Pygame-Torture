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
pygame.display.set_caption("Boilerplate Title")

class Square:
    speed = 7
    hops = 25 #These numbers don't mean much
    coeff = 2
  
    def __init__(self):
        self.size = 50 #This could also be a static variable but eh, too lazy
        self.xpos = (size[0]/2)-(self.size/2)
        self.ypos = (size[1]) - (self.size) - 50 #Just adding a "platform"
        self.bottom = self.ypos  #Must return here
        self.hitbox = pygame.Rect(self.xpos,self.ypos,self.size,self.size)
        self.speedy = 0 #Gonna use this to try and do speed

        
    def draw(self):
        pygame.draw.rect(screen,RED,self.hitbox)

    def move(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a] or keys[pygame.K_LEFT]: #Might be bad code but these serve it's purpose so no point in changing
            self.xpos -= Square.speed
        elif keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.xpos += Square.speed
        if self.bottom == self.ypos:
            if keys[pygame.K_w] or keys[pygame.K_UP] or keys[pygame.K_SPACE]:
                self.speedy = -self.hops

        self.ypos += self.speedy
        self.hitbox = pygame.Rect(self.xpos,self.ypos,self.size,self.size)
    #Quick writing sanity check, when ypos is a greater number than the platform, it is lower
    #I thought I was gonna write more but I'm really fine with this

    def gravity(self):
        if self.ypos < self.bottom:
            self.speedy += self.coeff

        if self.ypos > self.bottom:
            self.ypos = self.bottom
        print(self.ypos)


Block = Square()

# clock is used to set a max fps
clock = pygame.time.Clock()
 
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
     
    #clear the screen
    screen.fill(BLACK)
     
    # draw to the screen
    # YOUR CODE HERE
    Block.draw()
    Block.gravity()
    Block.move()


 
    # flip() updates the screen to make our changes visible
    pygame.display.flip()
     
    # how many updates per second
    clock.tick(60)
 
pygame.quit()