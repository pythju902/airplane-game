import pygame
import random
import sys

pygame.init()

# Screen
WIDTH = 600
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ultimate Dodge Game 🔥")

# Colors
BLUE = (0, 200, 255)
RED = (255, 50, 50)
GREEN = (50, 255, 100)
YELLOW = (255, 255, 50)
BLACK = (10, 10, 10)
WHITE = (255, 255, 255)

# Player
player_size = 50
player_x = WIDTH // 2
player_y = HEIGHT - 80
player_speed = 7

# Enemies
enemy_size = 50

def create_enemies():
    return [
        [random.randint(0, WIDTH - enemy_size), -100, RED],
        [random.randint(0, WIDTH - enemy_size), -300, GREEN],
        [random.randint(0, WIDTH - enemy_size), -500, YELLOW]
    ]

enemies = create_enemies()

# Score & Lives
score = 0
lives = 3

# Explosion effect
explosions = []

# Sound (simple beep)
pygame.mixer.init()
beep = pygame.mixer.Sound(pygame.mixer.get_init())  # fallback simple sound

clock = pygame.time.Clock()

def show_text(text, size, color, x, y):
    font = pygame.font.SysFont("Arial", size)
    render = font.render(text, True, color)
    screen.blit(render, (x, y))

def draw_glow_rect(color, rect):
    for i in range(5):
        pygame.draw.rect(screen, color, rect.inflate(i*4, i*4), 1)
    pygame.draw.rect(screen, color, rect)

def game_loop():
    global player_x, score, enemies, lives, explosions

    player_x = WIDTH // 2
    enemies = create_enemies()
    score = 0
    lives = 3
    explosions = []

    running = True
    game_over = False
    speed = 3

    while running:
        screen.fill(BLACK)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if game_over:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        return

        keys = pygame.key.get_pressed()

        if not game_over:
            # Movement
            if keys[pygame.K_LEFT] and player_x > 0:
                player_x -= player_speed
            if keys[pygame.K_RIGHT] and player_x < WIDTH - player_size:
                player_x += player_speed

            # Speed increase
            speed += 0.005

            # Enemies
            for enemy in enemies:
                enemy[1] += speed

                if enemy[1] > HEIGHT:
                    enemy[1] = -100
                    enemy[0] = random.randint(0, WIDTH - enemy_size)
                    score += 1

                # Collision
                if (player_x < enemy[0] + enemy_size and
                    player_x + player_size > enemy[0] and
                    player_y < enemy[1] + enemy_size and
                    player_y + player_size > enemy[1]):

                    explosions.append([enemy[0], enemy[1], 0])
                    lives -= 1
                    enemy[1] = -100
                    enemy[0] = random.randint(0, WIDTH - enemy_size)

                    if lives <= 0:
                        game_over = True

        # Draw player (glow)
        draw_glow_rect(BLUE, pygame.Rect(player_x, player_y, player_size, player_size))

        # Draw enemies
        for enemy in enemies:
            draw_glow_rect(enemy[2], pygame.Rect(enemy[0], enemy[1], enemy_size, enemy_size))

        # Explosion animation
        for exp in explosions:
            pygame.draw.circle(screen, RED, (exp[0]+25, exp[1]+25), exp[2], 2)
            exp[2] += 3

        # Score & Lives
        show_text(f"Score: {score}", 30, WHITE, 10, 10)
        show_text(f"Lives: {lives}", 30, GREEN, 450, 10)

        if game_over:
            show_text("GAME OVER", 60, RED, WIDTH//2 - 150, HEIGHT//2 - 50)
            show_text("Press ENTER", 30, BLUE, WIDTH//2 - 100, HEIGHT//2 + 20)

        pygame.display.update()
        clock.tick(60)

# Run
while True:
    game_loop()