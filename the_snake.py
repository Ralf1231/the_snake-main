"""Игра на клетчатом поле: собирайте яблоки, управляя змейкой стрелками."""

from random import choice

import pygame

SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE
BOARD_BACKGROUND_COLOR = (0, 0, 0)
BORDER_COLOR = (93, 216, 228)
APPLE_COLOR = (255, 0, 0)
SNAKE_COLOR = (0, 255, 0)
SPEED = 20

UP, DOWN = (0, -1), (0, 1)
LEFT, RIGHT = (-1, 0), (1, 0)
KEY_DIRECTIONS = {
    pygame.K_UP: UP, pygame.K_DOWN: DOWN,
    pygame.K_LEFT: LEFT, pygame.K_RIGHT: RIGHT,
}
CENTER = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()


class GameObject:
    """Объект игрового поля с координатами и цветом."""

    def __init__(self, position=CENTER, body_color=None):
        """Сохранить начальные координаты и цвет."""
        self.position = position
        self.body_color = body_color

    def draw(self):
        """Предоставить дочерним классам метод отрисовки."""
        pass

    def draw_cell(self, position):
        """Закрасить клетку и обвести её границу."""
        rect = pygame.Rect(position, (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(screen, self.body_color, rect)
        pygame.draw.rect(screen, BORDER_COLOR, rect, 1)


class Apple(GameObject):
    """Яблоко в свободной клетке поля."""

    def __init__(self, occupied_positions=()):
        """Выбрать клетку для первого яблока."""
        super().__init__(body_color=APPLE_COLOR)
        self.randomize_position(occupied_positions)

    def randomize_position(self, occupied_positions=()):
        """Выбрать свободную клетку или убрать яблоко при заполнении поля."""
        occupied = set(occupied_positions)
        free = [
            (x, y)
            for x in range(0, SCREEN_WIDTH, GRID_SIZE)
            for y in range(0, SCREEN_HEIGHT, GRID_SIZE)
            if (x, y) not in occupied
        ]
        self.position = choice(free) if free else None

    def draw(self):
        """Нарисовать яблоко на поле."""
        if self.position is not None:
            self.draw_cell(self.position)


class Snake(GameObject):
    """Змейка со списком сегментов от головы до хвоста."""

    def __init__(self):
        """Поместить зелёную змейку в центр поля."""
        super().__init__(body_color=SNAKE_COLOR)
        self.reset()

    def reset(self):
        """Начать движение вправо с одного сегмента."""
        self.positions = [CENTER]
        self.position = CENTER
        self.length = 1
        self.direction = RIGHT
        self.next_direction = None
        self.last = None

    def update_direction(self):
        """Применить выбранное направление и сбросить очередь поворота."""
        if self.next_direction is not None:
            self.direction = self.next_direction
            self.next_direction = None

    def get_head_position(self):
        """Вернуть координаты головы."""
        return self.positions[0]

    def move(self):
        """Сдвинуть голову на одну клетку с переходом через края поля."""
        x, y = self.get_head_position()
        dx, dy = self.direction
        self.position = (
            (x + dx * GRID_SIZE) % SCREEN_WIDTH,
            (y + dy * GRID_SIZE) % SCREEN_HEIGHT,
        )
        self.positions.insert(0, self.position)
        self.last = None
        if len(self.positions) > self.length:
            self.last = self.positions.pop()

    def grow(self):
        """Сохранить хвост при поедании яблока на текущем ходу."""
        self.length += 1
        if self.last is not None:
            self.positions.append(self.last)
            self.last = None

    def draw(self):
        """Стереть след хвоста и нарисовать сегменты змейки."""
        if self.last is not None:
            screen.fill(BOARD_BACKGROUND_COLOR,
                        pygame.Rect(self.last, (GRID_SIZE, GRID_SIZE)))
        for position in self.positions:
            self.draw_cell(position)


def handle_keys(game_object):
    """Обработать закрытие окна и выбрать допустимый поворот."""
    dx, dy = game_object.direction
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        if event.type == pygame.KEYDOWN:
            direction = KEY_DIRECTIONS.get(event.key)
            if direction is not None and direction != (-dx, -dy):
                game_object.next_direction = direction


def main():
    """Запустить игру и обновлять игровое поле до закрытия окна."""
    pygame.init()
    pygame.display.set_caption('Змейка')
    screen.fill(BOARD_BACKGROUND_COLOR)
    snake = Snake()
    apple = Apple(snake.positions)

    while True:
        clock.tick(SPEED)
        handle_keys(snake)
        snake.update_direction()
        snake.move()
        head = snake.get_head_position()

        if head == apple.position:
            snake.grow()
            apple.randomize_position(snake.positions)

        if head in snake.positions[1:] or apple.position is None:
            snake.reset()
            apple.randomize_position(snake.positions)
            screen.fill(BOARD_BACKGROUND_COLOR)

        snake.draw()
        apple.draw()
        pygame.display.update()


if __name__ == '__main__':
    main()
