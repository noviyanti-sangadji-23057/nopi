import pygame
import random
import sys

pygame.init()

# Window
WIDTH = 600
HEIGHT = 600
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Lion Catch Meat")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (200, 0, 0)

# Load images
bg = pygame.image.load("bacround.jpg")
bg = pygame.transform.scale(bg, (WIDTH, HEIGHT))

lion = pygame.image.load("singa.jpg")
lion = pygame.transform.scale(lion, (120, 100))

meat = pygame.image.load("daging.png")
meat = pygame.transform.scale(meat, (50, 50))

bomb = pygame.image.load("bom.png")
bomb = pygame.transform.scale(bomb, (50, 50))

# Lion Position
lion_x = WIDTH // 2 - 50
lion_y = HEIGHT - 120
lion_speed = 7

# Meat
meat_x = random.randint(0, WIDTH - 50)
meat_y = -50
meat_speed = 4

# Bomb
bomb_x = random.randint(0, WIDTH - 50)
bomb_y = -50
bomb_speed = 5

score = 0
level = 1

font = pygame.font.SysFont("Arial", 28)

clock = pygame.time.Clock()


def reset_bomb():
    return random.randint(0, WIDTH - 50), -50


def reset_meat():
    return random.randint(0, WIDTH - 50), -50


running = True
while running:
    clock.tick(60)
    win.blit(bg, (0, 0))

    # Event
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and lion_x > 0:
        lion_x -= lion_speed
    if keys[pygame.K_RIGHT] and lion_x < WIDTH - 120:
        lion_x += lion_speed

    # Move Meat
    meat_y += meat_speed

    if meat_y > HEIGHT:
        meat_x, meat_y = reset_meat()

    # Move Bomb
    bomb_y += bomb_speed

    if bomb_y > HEIGHT:
        bomb_x, bomb_y = reset_bomb()

    # Collision rectangles
    lion_rect = pygame.Rect(lion_x, lion_y, 120, 100)
    meat_rect = pygame.Rect(meat_x, meat_y, 50, 50)
    bomb_rect = pygame.Rect(bomb_x, bomb_y, 50, 50)

    # Collision with meat -> score + level increase
    if lion_rect.colliderect(meat_rect):
        score += 1
        meat_x, meat_y = reset_meat()

        # Level naik setiap 5 skor
        if score % 5 == 0:
            level += 1
            meat_speed += 1
            bomb_speed += 1

    # Collision with bomb -> Game Over
    if lion_rect.colliderect(bomb_rect):
        game_over_text = font.render("GAME OVER!", True, RED)
        win.blit(game_over_text, (220, 260))
        pygame.display.update()
        pygame.time.delay(2000)
        pygame.quit()
        sys.exit()

    # Draw
    win.blit(lion, (lion_x, lion_y))
    win.blit(meat, (meat_x, meat_y))
    win.blit(bomb, (bomb_x, bomb_y))

    # Text UI
    score_text = font.render(f"Score: {score}", True, BLACK)
    level_text = font.render(f"Level: {level}", True, BLACK)

    win.blit(score_text, (10, 10))
    win.blit(level_text, (10, 40))

    pygame.display.update()
