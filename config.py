import pygame

WIDTH, HEIGHT = 1200, 700
FPS = 60

# Цвета
BG_COLOR = (25, 20, 30)
PLATFORM_COLOR = (60, 55, 70)
PLAYER_COLOR = (120, 140, 180)
ENEMY_COLOR = (150, 80, 80)
ENEMY_ARCHER_COLOR = (100, 120, 80)
ENEMY_TANK_COLOR = (130, 100, 100)
DOOR_COLOR = (100, 120, 80)
UI_COLOR = (80, 75, 90)
TEXT_COLOR = (200, 195, 210)
FIREBALL_COLOR = (200, 100, 50)
ARROW_COLOR = (140, 120, 100)
SWORD_COLOR = (180, 180, 200)
SPEAR_COLOR = (160, 140, 120)
BOW_COLOR = (120, 100, 80)
STAFF_COLOR = (100, 80, 140)
OBSTACLE_COLOR = (80, 70, 85)
SPIKE_COLOR = (150, 60, 60)

# Pygame объекты
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Castle Roguelike")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)
small_font = pygame.font.Font(None, 24)
