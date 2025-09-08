"""Gadget list:-
    1. Smash The Ball
    2.Flash Speed Paddle
    """


import pygame


pygame.init()

# Window setup
width, height = 1000, 600
window = pygame.display.set_mode((width, height))
pygame.display.set_caption("EasyPlay")
directions = [0,1] # 0 = Top 1 = Bottom
angle = [0,1,2] #0[vel_y = 2*velcity_x], 1[x=y], 2[vel_x = 2*velcity_y]
player1 = 0
player2 = 0 


# Ball specs
radius = 20
x = width / 2-radius
y = height / 2-radius
GREEN = (0, 255, 0)  # RGB for green
BLACK = (0,0,0) #RGB for black
Canyon = (55, 118, 171) #RGB for Canyon Blue
ball_vel_x = 0.8
ball_vel_y = 0.8



# Paddle specs
RED = (255, 0, 0)
paddle_height = 100
paddle_width = 20
left_x = 100-paddle_width/2
left_y = height/2-paddle_height/2
right_x = width - (100 - paddle_width/2)
right_y = height/2 - paddle_height/2  
right_paddle_vel = 0
left_paddle_vel = 0




#Smash Variables
left_gadget = right_gadget = 0
left_remaining = right_remaining = 2


# Main loop
act = True
while act:
    #Used to clear the screen before drawing the next frame essential for smooth movement on screen
    window.fill(BLACK) 
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            act = False
            """This if ladder is only for right paddle"""
            #Checks if the arrow keys are pressed!
        elif event.type == pygame.KEYDOWN:
            #To check if UP arrow key is pressed
            if event.key == pygame.K_UP:
                right_paddle_vel = -0.8
            if event.key == pygame.K_DOWN:
                right_paddle_vel = 0.8
            #Smash for right paddle
            if event.key == pygame.K_RSHIFT and right_remaining>0:
                right_gadget = 1
            if event.key == pygame.K_3 and right_remaining>0:
                right_gadget = 2


            
            """This if ladder is only for left paddle"""
            if event.key == pygame.K_w:
                left_paddle_vel = -0.8
                
            if event.key == pygame.K_s:
             left_paddle_vel = 0.8
            #Smash for left paddle 
            if event.key == pygame.K_LSHIFT and left_remaining>0:
                left_gadget = 1
            if event.key == pygame.KEYUP:
             right_paddle_vel = 0
             left_paddle_vel = 0
            if event.key == pygame.K_4 and left_remaining>0:
                left_gadget = 2
    left_y += left_paddle_vel
    right_y += right_paddle_vel
    if x >= width - radius:
        player1 += 1
        x, y = width/2, height/2
        ball_vel_x *= -1
    if x <= radius:
        player2 += 1
        x, y = width/2, height/2
        ball_vel_x *= -1
            
                









    #Ball movement control
    if(y<=0+radius or y>=height-radius):
        #Reverses the ball velocity after hitting Y-axis boundary
        ball_vel_y *= -1
    #If the ball touches the RHS boundaries we retrieve it to its original position
    if(x>=width-radius):
        player1 += 1
        x = width / 2-radius
        y = height / 2-radius
        #To give bouncing effect
        ball_vel_x *= -1
    if(x<=0+radius):
         player2 += 1
         x = width / 2-radius
         y = height / 2-radius
         ball_vel_x = 0.4


    #Paddle movement control 
    """TO prevent Left paddle from going out of the boundary"""
    if left_y>= height-paddle_height:
        left_y = height-paddle_height
    if left_y<=0:
        left_y = 0
    """TO prevent Right paddle from going out of the boundary"""
    if right_y>= height-paddle_height:
        right_y = height-paddle_height
    if right_y<=0:
        right_y = 0
    x += ball_vel_x
    y += ball_vel_y

    


    #Paddle Collisions
    """To  make sure we only bounce the ball when it is in the range of paddle"""
    #For left paddle 
    if left_x<= x <= left_x+paddle_width:
            if left_y <= y <=left_y+paddle_height:
                x = left_x + paddle_width
                ball_vel_x *= -1
    if left_x<= x <= left_x+paddle_width:
            if left_y <= y <=left_y+paddle_height:
                x = left_x + paddle_width
                ball_vel_x *= -1
    
    
    


    #For right paddle
    if right_x<= x <= right_x+paddle_width:
            if right_y <= y <=right_y+paddle_height:
                x = right_x 
                ball_vel_x *= -1
    if right_x<= x <= right_x+paddle_width:
            if right_y <= y <=right_y+paddle_height:
                x = right_x 
                ball_vel_x *= -1
   
        

            



    #Smash Implementation
    #For left paddle
    if left_gadget ==1:
        if left_x<= x <= left_x+paddle_width:
         if left_y <= y <=left_y+paddle_height:
             x = left_x + paddle_width
             ball_vel_x *= -3.0
             left_gadget = 0
             left_remaining -= 1
    

    #For right paddle 
    if right_gadget ==1:
        if right_x<= x <= right_x+paddle_width:
            if right_y <= y <=right_y+paddle_height:
                x = right_x 
                ball_vel_x *= -3.0
                right_gadget = 0
                right_remaining -=1
            else:
                ball_vel_x *= -1



    #Flash Implementation
     #For left paddle
    if left_gadget == 2:
        left_y = y
        left_gadget = 0
        left_remaining -= 1
     #For right paddle
    if right_gadget == 2:
        right_y = y
        right_gadget = 0
        right_remaining -= 1

    



    #Movements loop
    x += ball_vel_x
    y += ball_vel_y
    right_y += right_paddle_vel
    left_y += left_paddle_vel
    


    #Score Board
    font = pygame.font.SysFont('calibiri', 35) #Fetches the font
    score = font.render("Player1:" + str(player1),True, Canyon)#Used the font
    window.blit(score,(30,30))#Shows the score on the window
    score = font.render("Player2:" + str(player2),True, Canyon)#Used the font
    window.blit(score,(800,30))




    


    # Draws the ball
    pygame.draw.circle(window, GREEN, (int(x), int(y)), radius)
    x += ball_vel_x
    y += ball_vel_y


    # Draws paddles
    pygame.draw.rect(window, RED, pygame.Rect(int(left_x), int(left_y), paddle_width, paddle_height))
    pygame.draw.rect(window, RED, pygame.Rect(int(right_x), int(right_y), paddle_width, paddle_height))


    #To indicate if user has used a smash power!
     #For left paddle 
    if left_gadget == 1:
        pygame.draw.circle(window, Canyon, (left_x + 10, left_y +10), 7)
    
    if right_gadget == 1:
        pygame.draw.circle(window, Canyon, (right_x + 10, right_y +10), 7)
    

    # Update display after all the changes
    pygame.display.update()






