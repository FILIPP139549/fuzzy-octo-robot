import pygame
import random
import sys

# 1) Инициализация Pygame
pygame.init()

# 2) Настройки игры
WIDTH, HEIGHT = 800, 600
FPS = 60
PLAYER_SIZE = 50
ENEMY_SIZE = 30
PLAYER_SPEED = 8
ENEMY_SPEED = 5
SPAWN_RATE = 30  # Частота появления врагов

# 3) Цвета
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
BLACK = (0, 0, 0)

# 4) Создание окна
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Избегай блоков!")
clock = pygame.time.Clock()


# 5) Класс игрока
class Player:
    def __init__(self):
        self.rect = pygame.Rect(WIDTH // 2, HEIGHT - 100, PLAYER_SIZE, PLAYER_SIZE)
        self.color = BLUE
        self.score = 0

    def move(self, keys):
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= PLAYER_SPEED
        if keys[pygame.K_RIGHT] and self.rect.right < WIDTH:
            self.rect.x += PLAYER_SPEED
        if keys[pygame.K_UP] and self.rect.top > 0:
            self.rect.y -= PLAYER_SPEED
        if keys[pygame.K_DOWN] and self.rect.bottom < HEIGHT:
            self.rect.y += PLAYER_SPEED

    def draw(self):
        pygame.draw.rect(screen, self.color, self.rect)


# 6) Класс врагов
class Enemy:
    def __init__(self):
        self.rect = pygame.Rect(
            random.randint(0, WIDTH - ENEMY_SIZE),
            -ENEMY_SIZE,
            ENEMY_SIZE,
            ENEMY_SIZE
        )
        self.color = RED
        self.speed = random.randint(3, 7)

    def update(self):
        self.rect.y += self.speed
        return self.rect.y > HEIGHT  # Возвращает True если враг ушел за экран

    def draw(self):
        pygame.draw.rect(screen, self.color, self.rect)


# 7) Основная функция игры
def main():
    player = Player()
    enemies = []
    font = pygame.font.Font(None, 36)
    game_over = False

    while True:
        # 8) Обработка событий
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r and game_over:
                    # Рестарт игры
                    return main()

        if not game_over:
            # 9) Управление игроком
            keys = pygame.key.get_pressed()
            player.move(keys)

            # 10) Спавн врагов
            if random.randint(1, SPAWN_RATE) == 1:
                enemies.append(Enemy())

            # 11) Обновление врагов
            for enemy in enemies[:]:
                if enemy.update():
                    enemies.remove(enemy)
                    player.score += 1

            # 12) Проверка столкновений
            for enemy in enemies:
                if player.rect.colliderect(enemy.rect):
                    game_over = True

        # 13) Отрисовка
        screen.fill(BLACK)

        # Рисуем игрока и врагов
        player.draw()
        for enemy in enemies:
            enemy.draw()

        # 14) Отображение счета
        score_text = font.render(f"Счет: {player.score}", True, WHITE)
        screen.blit(score_text, (10, 10))

        # 15) Экран игры окончен
        if game_over:
            game_over_text = font.render("ИГРА ОКОНЧЕНА! Нажми R для рестарта", True, WHITE)
            screen.blit(game_over_text, (WIDTH // 2 - 200, HEIGHT // 2))

        # 16) Обновление экрана
        pygame.display.flip()
        clock.tick(FPS)


# Запуск игры
if __name__ == "__main__":
    main()