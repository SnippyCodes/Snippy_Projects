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

# Players score
player1 = 0
player2 = 0

# Ball specs
radius = 20
x = width / 2 - radius
y = height / 2 - radius
ball_vel_x = 0.8
ball_vel_y = 0.8
GREEN = (0, 255, 0)
BLACK = (0, 0, 0)
Canyon = (55, 118, 171)

# Paddle specs
RED = (255, 0, 0)
paddle_height = 100
paddle_width = 20
left_x = 100 - paddle_width / 2
left_y = height / 2 - paddle_height / 2
right_x = width - (100 - paddle_width / 2)
right_y = height / 2 - paddle_height / 2
right_paddle_vel = 0
left_paddle_vel = 0

# Smash Variables
left_gadget = right_gadget = 0
left_remaining = right_remaining = 2

# Main loop
act = True
while act:
    window.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            act = False

        elif event.type == pygame.KEYDOWN:
            # Right paddle
            if event.key == pygame.K_UP:
                right_paddle_vel = -1.0
            if event.key == pygame.K_DOWN:
                right_paddle_vel = 1.0
            if event.key == pygame.K_RSHIFT and right_remaining > 0:
                right_gadget = 1
            if event.key == pygame.K_3 and right_remaining > 0:
                right_gadget = 2

            # Left paddle
            if event.key == pygame.K_w:
                left_paddle_vel = -1.0
            if event.key == pygame.K_s:
                left_paddle_vel = 1.0
            if event.key == pygame.K_LSHIFT and left_remaining > 0:
                left_gadget = 1
            if event.key == pygame.K_4 and left_remaining > 0:
                left_gadget = 2

        elif event.type == pygame.KEYUP:
            right_paddle_vel = 0
            left_paddle_vel = 0

    # Ball movement control (top/bottom walls)
    if y <= 0 + radius or y >= height - radius:
        ball_vel_y *= -1

    # Left / right scoring
    if x >= width - radius:
        player1 += 1
        x, y = width / 2, height / 2
        ball_vel_x *= -1
    if x <= 0 + radius:
        player2 += 1
        x, y = width / 2, height / 2
        ball_vel_x *= -1

    # Prevent paddles from going outside
    left_y += left_paddle_vel
    right_y += right_paddle_vel
    if left_y >= height - paddle_height:
        left_y = height - paddle_height
    if left_y <= 0:
        left_y = 0
    if right_y >= height - paddle_height:
        right_y = height - paddle_height
    if right_y <= 0:
        right_y = 0

    # Rectangles for collision
    ball_rect = pygame.Rect(int(x - radius), int(y - radius), radius * 2, radius * 2)
    left_paddle_rect = pygame.Rect(int(left_x), int(left_y), paddle_width, paddle_height)
    right_paddle_rect = pygame.Rect(int(right_x), int(right_y), paddle_width, paddle_height)

    # Paddle collisions
    if ball_rect.colliderect(left_paddle_rect):
        x = left_x + paddle_width + radius
        ball_vel_x *= -1
    if ball_rect.colliderect(right_paddle_rect):
        x = right_x - radius
        ball_vel_x *= -1

    # Smash Implementation
    if left_gadget == 1 and ball_rect.colliderect(left_paddle_rect):
        x = left_x + paddle_width + radius
        ball_vel_x *= -3.0
        left_gadget = 0
        left_remaining -= 1

    if right_gadget == 1 and ball_rect.colliderect(right_paddle_rect):
        x = right_x - radius
        ball_vel_x *= -3.0
        right_gadget = 0
        right_remaining -= 1

    # Flash Implementation
    if left_gadget == 2:
        left_y = y
        left_gadget = 0
        left_remaining -= 1
    if right_gadget == 2:
        right_y = y
        right_gadget = 0
        right_remaining -= 1

    # Update ball position (only once!)
    x += ball_vel_x
    y += ball_vel_y

    # Score Board
    font = pygame.font.SysFont('calibiri', 35)
    score = font.render("Player1:" + str(player1), True, Canyon)
    window.blit(score, (30, 30))
    score = font.render("Player2:" + str(player2), True, Canyon)
    window.blit(score, (800, 30))

    # Draw Ball
    pygame.draw.circle(window, GREEN, (int(x), int(y)), radius)

    # Draw Paddles
    pygame.draw.rect(window, RED, left_paddle_rect)
    pygame.draw.rect(window, RED, right_paddle_rect)

    # Indicate smash active
    if left_gadget == 1:
        pygame.draw.circle(window, Canyon, (int(left_x + 10), int(left_y + 10)), 7)
    if right_gadget == 1:
        pygame.draw.circle(window, Canyon, (int(right_x + 10), int(right_y + 10)), 7)

    pygame.display.update()






