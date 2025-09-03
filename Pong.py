import pygame

pygame.init()

# Window setup
width, height = 1000, 700
window = pygame.display.set_mode((width, height))
pygame.display.set_caption("EasyPlay")

# Ball specs
radius = 20
x = width / 2-radius
y = height / 2-radius
GREEN = (0, 255, 0)  # RGB for green

# Paddle specs
paddle_height = 10
paddle_width = 100
RED = (255, 0, 0)

left_x = 100-paddle_width//2
right_x = width - 100 - paddle_width//2

# Centered Y positions (so they start in the middle vertically)
left_y = (height - paddle_height) // 2
right_y = (height - paddle_height) // 2  

# Main loop
act = True
while act:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            act = False

    # Draws the ball
    pygame.draw.circle(window, GREEN, (int(x), int(y)), radius)

    # Draws paddles
    pygame.draw.rect(window, RED, pygame.Rect(int(left_x), int(left_y), paddle_width, paddle_height))
    pygame.draw.rect(window, RED, pygame.Rect(int(right_x), int(right_y), paddle_width, paddle_height))

    # Update display
    pygame.display.update()






