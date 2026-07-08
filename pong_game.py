"""
TUGAS PRAKTIKUM SESI 14
KONSEP TEKNIK PEMBANGUNAN GAME AI
Board Game: PONG GAME

Dibuat mengikuti 6 tahapan:
1. Persiapan Lingkungan
2. Membuat Paddle dan Bola
3. Fungsi Gerakan Bola dan Paddle
4. AI untuk Opponent
5. Kontrol Pemain
6. Loop Utama
"""

import pygame
import random

# ============================================
# TAHAP 1: PERSIAPAN LINGKUNGAN
# ============================================
pygame.init()

# Konfigurasi layar
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong Game")

# Warna
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# FPS
clock = pygame.time.Clock()
FPS = 60

# ============================================
# TAHAP 2: MEMBUAT PADDLE DAN BOLA
# ============================================
paddle_width, paddle_height = 10, 100
player = pygame.Rect(50, HEIGHT // 2 - paddle_height // 2, paddle_width, paddle_height)
opponent = pygame.Rect(WIDTH - 60, HEIGHT // 2 - paddle_height // 2, paddle_width, paddle_height)

ball_size = 15
ball = pygame.Rect(WIDTH // 2 - ball_size // 2, HEIGHT // 2 - ball_size // 2, ball_size, ball_size)
ball_speed_x = 5 * random.choice((1, -1))
ball_speed_y = 5 * random.choice((1, -1))

player_speed = 6
opponent_speed = 6


# ============================================
# TAHAP 3: FUNGSI GERAKAN BOLA DAN PADDLE
# ============================================
def reset_ball():
    global ball_speed_x, ball_speed_y
    ball.center = (WIDTH // 2, HEIGHT // 2)
    ball_speed_x *= random.choice((1, -1))
    ball_speed_y *= random.choice((1, -1))


def move_ball():
    global ball_speed_x, ball_speed_y
    ball.x += ball_speed_x
    ball.y += ball_speed_y

    if ball.top <= 0 or ball.bottom >= HEIGHT:
        ball_speed_y *= -1

    if ball.left <= 0 or ball.right >= WIDTH:
        reset_ball()

    if ball.colliderect(player) or ball.colliderect(opponent):
        ball_speed_x *= -1


# ============================================
# TAHAP 4: AI UNTUK OPPONENT
# ============================================
def move_opponent():
    if opponent.centery < ball.centery:
        opponent.y += opponent_speed
    if opponent.centery > ball.centery:
        opponent.y -= opponent_speed

    # Batas layar
    if opponent.top <= 0:
        opponent.top = 0
    if opponent.bottom >= HEIGHT:
        opponent.bottom = HEIGHT


# ============================================
# TAHAP 5: KONTROL PEMAIN
# ============================================
def move_player():
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP] and player.top > 0:
        player.y -= player_speed
    if keys[pygame.K_DOWN] and player.bottom < HEIGHT:
        player.y += player_speed


# ============================================
# TAHAP 6: LOOP UTAMA
# ============================================
def main():
    running = True
    while running:
        screen.fill(BLACK)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        move_player()
        move_opponent()
        move_ball()

        pygame.draw.rect(screen, WHITE, player)
        pygame.draw.rect(screen, WHITE, opponent)
        pygame.draw.ellipse(screen, WHITE, ball)
        pygame.draw.aaline(screen, WHITE, (WIDTH // 2, 0), (WIDTH // 2, HEIGHT))

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
