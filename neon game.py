import pygame
import random
import sys
import os

pygame.init()
pygame.mixer.init()

# MUSIC LOAD
pygame.mixer.music.load("music.mp3")
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)

hit_sound = pygame.mixer.Sound("hit.wav")
hit_sound.set_volume(0.8)

# Screen
WIDTH, HEIGHT = 600, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🔥 Neon Survival X 🔥")

# Colors
BLUE = (0, 200, 255)
RED = (255, 50, 50)
GREEN = (50, 255, 100)
YELLOW = (255, 255, 50)
PURPLE = (180, 0, 255)
BLACK = (10, 10, 10)
WHITE = (255, 255, 255)

player_size = 50
player_speed = 7

HIGH_SCORE_FILE = "highscore.txt"

def load_high_score():
    if not os.path.exists(HIGH_SCORE_FILE):
        return 0
    with open(HIGH_SCORE_FILE, "r") as f:
        return int(f.read())

def save_high_score(score):
    with open(HIGH_SCORE_FILE, "w") as f:
        f.write(str(score))

def glow_rect(color, rect):
    for i in range(4):
        pygame.draw.rect(screen, color, rect.inflate(i*6, i*6), 1)
    pygame.draw.rect(screen, color, rect)

def draw_text(text, size, color, x, y):
    font = pygame.font.SysFont("Arial", size)
    render = font.render(text, True, color)
    screen.blit(render, (x, y))

# MENU
def menu():
    while True:
        screen.fill(BLACK)

        draw_text("🔥 NEON SURVIVAL X 🔥", 45, PURPLE, 60, 150)
        draw_text("Made by Seema 👑", 20, WHITE, 220, 200)

        start_btn = pygame.Rect(200, 300, 200, 50)
        quit_btn = pygame.Rect(200, 380, 200, 50)

        glow_rect(GREEN, start_btn)
        glow_rect(RED, quit_btn)

        draw_text("START", 30, WHITE, 260, 310)
        draw_text("QUIT", 30, WHITE, 270, 390)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if start_btn.collidepoint(event.pos):
                    game_loop()
                if quit_btn.collidepoint(event.pos):
                    pygame.quit()
                    sys.exit()

        pygame.display.update()

# GAME LOOP
def game_loop():
    player_x = WIDTH // 2
    player_y = HEIGHT - 80

    enemies = [
        [random.randint(0, WIDTH-50), -100, RED],
        [random.randint(0, WIDTH-50), -300, GREEN],
        [random.randint(0, WIDTH-50), -500, YELLOW]
    ]

    powerups = []
    explosions = []

    score = 0
    lives = 3
    speed = 3
    shield = False
    slow = False

    high_score = load_high_score()

    clock = pygame.time.Clock()
    game_over = False

    while True:
        screen.fill(BLACK)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if game_over:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        if score > high_score:
                            save_high_score(score)
                        return

        keys = pygame.key.get_pressed()

        if not game_over:
            if keys[pygame.K_LEFT] and player_x > 0:
                player_x -= player_speed
            if keys[pygame.K_RIGHT] and player_x < WIDTH-player_size:
                player_x += player_speed

            speed += 0.005

            # POWERUPS SPAWN
            if random.randint(1, 200) == 1:
                powerups.append([random.randint(0, WIDTH-30), -50, random.choice(["shield","slow"])])

            for p in powerups:
                p[1] += 4

                if player_x < p[0]+30 and player_x+50 > p[0] and player_y < p[1]+30:
                    if p[2] == "shield":
                        shield = True
                    if p[2] == "slow":
                        slow = True
                    powerups.remove(p)

            # ENEMIES
            for enemy in enemies:
                move_speed = speed if not slow else speed/2
                enemy[1] += move_speed

                if enemy[1] > HEIGHT:
                    enemy[1] = -100
                    enemy[0] = random.randint(0, WIDTH-50)
                    score += 1

                if (player_x < enemy[0]+50 and player_x+50 > enemy[0] and player_y < enemy[1]+50):
                    hit_sound.play()   # 🔊 SOUND
                    if shield:
                        shield = False
                    else:
                        lives -= 1
                        explosions.append([enemy[0], enemy[1], 0])
                        if lives <= 0:
                            game_over = True

        # PLAYER
        glow_rect(BLUE, pygame.Rect(player_x, player_y, 50, 50))

        # ENEMIES DRAW
        for enemy in enemies:
            glow_rect(enemy[2], pygame.Rect(enemy[0], enemy[1], 50, 50))

        # POWERUPS DRAW
        for p in powerups:
            color = PURPLE if p[2]=="shield" else YELLOW
            pygame.draw.circle(screen, color, (p[0], p[1]), 10)

        # EXPLOSIONS
        for e in explosions:
            pygame.draw.circle(screen, RED, (e[0]+25, e[1]+25), e[2], 2)
            e[2] += 3

        # UI
        draw_text(f"Score: {score}", 25, WHITE, 10, 10)
        draw_text(f"Lives: {lives}", 25, GREEN, 450, 10)
        draw_text(f"High: {high_score}", 25, YELLOW, 230, 10)

        if shield:
            draw_text("SHIELD ON", 20, PURPLE, 230, 50)
        if slow:
            draw_text("SLOW MODE", 20, BLUE, 230, 70)

        if game_over:
            draw_text("GAME OVER", 50, RED, 150, 250)
            draw_text("Press ENTER", 25, WHITE, 220, 320)

        pygame.display.update()
        clock.tick(60)

# RUN
menu()