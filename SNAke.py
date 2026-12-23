import random
import sys
import pygame


# Константы 
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SNAKE_BLOCK = 10
SNAKE_SPEED = 15
GRID_SIZE = 10

WHITE = (255, 255, 255)
YELLOW = (255, 255, 102)
BLACK = (0, 0, 0)
RED = (213, 50, 80)
GREEN = (0, 255, 0)
BLUE = (50, 153, 213)


# Инициализация
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()
font_style = pygame.font.SysFont(None, 50)
score_font = pygame.font.SysFont(None, 35)


def show_score(score: int) -> None:
    """Отображает текущий счёт в левом верхнем углу."""
    value = score_font.render(f"Your Score: {score}", True, YELLOW)
    screen.blit(value, [0, 0])


def draw_snake(snake_body: list[list[int]]) -> None:
    """Рисует все сегменты змейки."""
    for segment in snake_body:
        pygame.draw.rect(
            screen, GREEN, [segment[0], segment[1], SNAKE_BLOCK, SNAKE_BLOCK]
        )


def draw_food(food_x: int, food_y: int) -> None:
    """Рисует еду в заданных координатах."""
    pygame.draw.rect(screen, WHITE, [food_x, food_y, SNAKE_BLOCK, SNAKE_BLOCK])


def show_message(msg: str, color: tuple[int, int, int]) -> None:
    """Выводит сообщение по центру экрана."""
    text_surface = font_style.render(msg, True, color)
    text_rect = text_surface.get_rect(center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 3))
    screen.blit(text_surface, text_rect)


def spawn_food() -> tuple[int, int]:
    """Генерирует случайную позицию еды, выровненную по сетке."""
    max_x = SCREEN_WIDTH - SNAKE_BLOCK
    max_y = SCREEN_HEIGHT - SNAKE_BLOCK
    food_x = round(random.randrange(0, max_x) / GRID_SIZE) * GRID_SIZE
    food_y = round(random.randrange(0, max_y) / GRID_SIZE) * GRID_SIZE
    return food_x, food_y


def check_wall_collision(x: int, y: int) -> bool:
    """Проверяет столкновение головы со стенами."""
    return x >= SCREEN_WIDTH or x < 0 or y >= SCREEN_HEIGHT or y < 0


def check_self_collision(snake_body: list[list[int]]) -> bool:
    """Проверяет столкновение головы с телом змейки."""
    head = snake_body[-1]
    return head in snake_body[:-1]


def handle_events(dx: int, dy: int) -> tuple[bool, int, int]:
    """Обрабатывает события клавиатуры.

    Возвращает (game_over, dx, dy).
    Управление: стрелки или WASD.
    Запрещён разворот на 180 градусов.
    """
    game_over = False
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True
        elif event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_LEFT, pygame.K_a) and dx == 0:
                dx, dy = -SNAKE_BLOCK, 0
            elif event.key in (pygame.K_RIGHT, pygame.K_d) and dx == 0:
                dx, dy = SNAKE_BLOCK, 0
            elif event.key in (pygame.K_UP, pygame.K_w) and dy == 0:
                dx, dy = 0, -SNAKE_BLOCK
            elif event.key in (pygame.K_DOWN, pygame.K_s) and dy == 0:
                dx, dy = 0, SNAKE_BLOCK
    return game_over, dx, dy


def game_loop() -> None:
    """Главный цикл игры."""
    game_over = False
    game_close = False

    head_x = SCREEN_WIDTH // 2
    head_y = SCREEN_HEIGHT // 2
    dx = 0
    dy = 0

    snake_body: list[list[int]] = []
    snake_length = 1
    food_x, food_y = spawn_food()

    while not game_over:
        # Экран проигрыша
        while game_close:
            screen.fill(BLUE)
            show_message("You Lost! Press C-Play Again or Q-Quit", RED)
            show_score(snake_length - 1)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    game_over = True
                    game_close = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    elif event.key == pygame.K_c:
                        game_loop()
                        return
                    
            if game_close:
                continue

        if game_over:
            break

        # Обработка событий
        game_over, dx, dy = handle_events(dx, dy)

        # Столкновение со стенами
        if check_wall_collision(head_x, head_y):
            game_close = True

        # Движение головы
        head_x += dx
        head_y += dy

        # Отрисовка фона и еды
        screen.fill(BLACK)
        draw_food(food_x, food_y)

        # Обновление тела змейки
        head = [head_x, head_y]
        snake_body.append(head)
        if len(snake_body) > snake_length:
            del snake_body[0]

        if check_self_collision(snake_body):
            game_close = True

        draw_snake(snake_body)
        show_score(snake_length - 1)
        pygame.display.update()

        # Поедание еды
        if head_x == food_x and head_y == food_y:
            food_x, food_y = spawn_food()
            snake_length += 1

        clock.tick(SNAKE_SPEED)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    game_loop()

# Тест