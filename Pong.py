import pygame
pygame.init()
width, height= 1000, 700
window = pygame.display.set_mode((width,height)) #creates a blank window screen with specified pixels
act = True
pygame.display.set_caption("EasyPlay") #Names the pygame window to desired window we want it in


#Ball specs
radius = 20
x = width/2-radius
y = height/2-radius
GREEN = (0,0,255)

#paddle specs
left_x, right_x=
left_y, right_y=
paddle_height=25
paddle_width =100


while act:
    for i in pygame.event.get():
         #Stores all the actions of the user on the window in variable i
        if i.type == pygame.QUIT:
            act = False
    pygame.draw.circle(window, GREEN, (x,y), radius ) #Actually draws the ball
    pygame.display.update()
    pygame.rect(window, RED, pygame.Rect(left_x, left_y, paddle_height, paddle_width))
    pygame.rect(window, RED, pygame.Rect(right_x, right_y, right_height, right_width))







