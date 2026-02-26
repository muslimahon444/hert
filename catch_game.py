import pygame
import random

# Инициализация
pygame.init()

# Размер окна
WIDTH = 600
HEIGHT = 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Поймай квадрат")

# Цвета
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)

# Игрок
player_size = 50
player_x = WIDTH // 2
player_y = HEIGHT - 60
player_speed = 5

# Цель
target_size = 30
target_x = random.randint(0, WIDTH - target_size)
target_y = random.randint(0, HEIGHT - target_size)

score = 0
font = pygame.font.SysFont(None, 36)

clock = pygame.time.Clock()

running = True
while running:
    clock.tick(60)  # 60 FPS
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Управление
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < WIDTH - player_size:
        player_x += player_speed
    if keys[pygame.K_UP] and player_y > 0:
        player_y -= player_speed
    if keys[pygame.K_DOWN] and player_y < HEIGHT - player_size:
        player_y += player_speed

    # Проверка столкновения
    if (player_x < target_x + target_size and
        player_x + player_size > target_x and
        player_y < target_y + target_size and
        player_y + player_size > target_y):

        score += 1
        target_x = random.randint(0, WIDTH - target_size)
        target_y = random.randint(0, HEIGHT - target_size)

    # Рисуем объекты
    pygame.draw.rect(screen, BLUE, (player_x, player_y, player_size, player_size))
    pygame.draw.rect(screen, RED, (target_x, target_y, target_size, target_size))

    # Счёт
    score_text = font.render(f"Счёт: {score}", True, (0, 0, 0))
    screen.blit(score_text, (10, 10))

    pygame.display.flip()

pygame.quit()
