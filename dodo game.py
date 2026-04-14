import pygame
import random
import sys

pygame.init()

# Screen
WIDTH = 600
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pro Dodge Game 🔥")

# Colors
BLUE = (0, 150, 255)
RED = (255, 50, 50)
GREEN = (50, 255, 100)
YELLOW = (255, 255, 50)
BLACK = (20, 20, 20)
WHITE = (255, 255, 255)

# Player
player_size = 50
player_x = WIDTH // 2
player_y = HEIGHT - 80
player_speed = 7

# Enemies (3 boxes)
enemy_size = 50
enemies = []

def create_enemies():
    return [
        [random.randint(0, WIDTH - enemy_size), -100, RED],
        [random.randint(0, WIDTH - enemy_size), -300, GREEN],
        [random.randint(0, WIDTH - enemy_size), -500, YELLOW]
    ]

enemies = create_enemies()

# Score
score = 0
font = pygame.font.SysFont("Arial", 30)

clock = pygame.time.Clock()

def show_text(text, size, color, x, y):
    font = pygame.font.SysFont("Arial", size)
    render = font.render(text, True, color)
    screen.blit(render, (x, y))

def game_loop():
    global player_x, score, enemies

    player_x = WIDTH // 2
    enemies = create_enemies()
    score = 0

    running = True
    game_over = False
    speed = 3   # start slow

    while running:
        screen.fill(BLACK)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if game_over:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        return  # restart with ENTER

        keys = pygame.key.get_pressed()

        if not game_over:
            # Player movement
            if keys[pygame.K_LEFT] and player_x > 0:
                player_x -= player_speed
            if keys[pygame.K_RIGHT] and player_x < WIDTH - player_size:
                player_x += player_speed

            # Increase speed gradually
            speed += 0.005

            # Move enemies
            for enemy in enemies:
                enemy[1] += speed

                # Reset enemy
                if enemy[1] > HEIGHT:
                    enemy[1] = -100
                    enemy[0] = random.randint(0, WIDTH - enemy_size)
                    score += 1

                # Collision
                if (player_x < enemy[0] + enemy_size and
                    player_x + player_size > enemy[0] and
                    player_y < enemy[1] + enemy_size and
                    player_y + player_size > enemy[1]):
                    game_over = True

        # Draw player
        pygame.draw.rect(screen, BLUE, (player_x, player_y, player_size, player_size))

        # Draw enemies
        for enemy in enemies:
            pygame.draw.rect(screen, enemy[2], (enemy[0], enemy[1], enemy_size, enemy_size))

        # Score
        show_text(f"Score: {score}", 30, WHITE, 10, 10)

        if game_over:
            show_text("GAME OVER", 60, RED, WIDTH//2 - 150, HEIGHT//2 - 50)
            show_text("Press ENTER to Restart", 30, GREEN, WIDTH//2 - 170, HEIGHT//2 + 20)

        pygame.display.update()
        clock.tick(60)

# Run game
while True:
    game_loop()