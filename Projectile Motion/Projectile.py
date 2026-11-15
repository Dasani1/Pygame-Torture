import pygame
 
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GRAY = (169,169,169)
 
# initialize pygame
pygame.init()
screen_size = (1200, 800)
menu_dim = (400,200)
 
# create a window
screen = pygame.display.set_mode(screen_size)
pygame.display.set_caption("pygame Test")


#I'm gonna make a menu simulation of this later
class Button:
    def __init__(self,x,y,sx,sy,text):
        self.text = str(text)
        self.x = x
        self.y = y
        self.scalex = sx
        self.scaley = sy
        self.state = False
        self.pressed = False
        self.hitbox = pygame.Rect(self.x,self.y,sx,sy)
        self.font = pygame.font.Font("freesansbold.ttf",int(self.scalex/8)) #Arbitrary number I don't know how to scale text

    def click(self): #Could probably delete?
        pass
    def draw(self):
        text = self.font.render(self.text,GRAY,BLACK)
        if self.pressed:
            pygame.draw.rect(screen,WHITE,self.hitbox)
        else:
            pygame.draw.rect(screen,RED,self.hitbox)
        screen.blit(text,(self.x+(self.scalex/6),self.y+(self.scaley/6))) #I'll line it up later

    def getBox(self):
        return self.hitbox

    def getText(self):
        print(self.text)
        return self.text
    
    def setPressed(self,val):
        self.pressed = val
        

class Slider(Button): #Slider bar
    def __init__(self,min,max,inc,x,y,text):
        width = 100
        height = 100 #Default values cause I'm lazy
        super().__init__(x,y,width,height,text)

        self.min = min #Slider Min Max range
        self.max = max
        self.inc = inc #increment
        self.text = text


#The Square/Circle in Question

class Projectile(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        scale = 0.25 #Scales the Circle to appropriate size saving the ratio of the image
        self.circle = "Projectile Motion/Circle.png"
        self.square = "Projectile Motion/Square.png"
        original = pygame.image.load(self.circle).convert_alpha()
        width = int(original.get_width() * scale)
        height = int(original.get_height() * scale)
        self.image = pygame.transform.scale(original,(width,height)) #I'm so washed I used like 3 ai searches for all this
        self.rect = self.image.get_bounding_rect()
        self.image = self.image.subsurface(self.rect).copy() #These get rid of the white space around the circle image
        self.rect = self.image.get_rect()
        self.speedx = 1
        self.speedy = 1

        self.rect.x, self.rect.y= 100,100 #Current values


    def move(self):
        screen.blit(self.image, self.rect)
        self.rect.y += self.speedy
        #Very simple up and down motion so far

        if self.rect.bottom== screen_size[1]:
            self.speedy *= -1
        elif self.rect.y == 0:
            self.speedy *= -1

        print(self.rect.y)

    def gravity(self):
        pass

state = True #Static variable to change states 

# clock is used to set a max fps
clock = pygame.time.Clock()
#Global Variables
menu = True
simulation = False
settings = False

    


Menu = Button(screen_size[0]/2-menu_dim[0]/2,screen_size[1]/2-menu_dim[1]/2,menu_dim[0],menu_dim[1],"Start")
Fly = Projectile()
velocity = Slider(-10,10,1,200,200,"Vi")
accel = Slider(-5,5,0.5,200,400,"Acceleration")
time = Slider(-10,10,0.25,200,600, "t")


menu_Buttons = [Menu]
settings_Buttons = [velocity,accel,time]
simulation_Buttons =[]

 
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if menu:
                if event.button == 1 and pygame.Rect.collidepoint(Menu.getBox(),event.pos):
                    Menu.setPressed(True)
            elif settings:
                for i in range(len(settings_Buttons)):
                    if event.button == 1 and pygame.Rect.collidepoint(settings_Buttons[i].getBox(),event.pos):
                        settings_Buttons[i].setPressed(True)

            elif simulation:
                pass
        if event.type == pygame.MOUSEBUTTONUP:
            if menu:
                if event.button == 1 and pygame.Rect.collidepoint(Menu.getBox(),event.pos):
                    Menu.setPressed(False)
                    Menu.state = True
                else:
                    Menu.setPressed(False)

            elif settings:
                for i in range(len(settings_Buttons)):
                    if event.button == 1 and pygame.Rect.collidepoint(settings_Buttons[i].getBox(),event.pos):
                        settings_Buttons[i].setPressed(False)
                        settings_Buttons[i].getText()
                        
                    else:
                        settings_Buttons[i].setPressed(False)
            elif simulation:
                pass
     
    #clear the screen
    screen.fill(GRAY)
     
    # draw to the screen
    # YOUR CODE HERE
    if Menu.state:
        menu = False
        settings = True
    if menu:
        Menu.draw()
    if settings:
        for i in range(len(settings_Buttons)):
            settings_Buttons[i].draw()
    if simulation:  
        Fly.move()
 
    # flip() updates the screen to make our changes visible
    pygame.display.flip()
     
    # how many updates per second
    clock.tick(180)
 
pygame.quit()