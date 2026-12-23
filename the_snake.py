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
