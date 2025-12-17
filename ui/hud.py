import pygame
from config import UI_COLOR, TEXT_COLOR, WIDTH, HEIGHT


def draw_ui(screen, player):
    # Панель здоровья
    pygame.draw.rect(screen, UI_COLOR, (20, 20, 204, 30))
    pygame.draw.rect(screen, (150, 50, 50), (22, 22, 200, 26))
    health_width = int((player.health / player.max_health) * 200)
    pygame.draw.rect(screen, (200, 80, 80), (22, 22, health_width, 26))

    # Текущее оружие
    weapon_text = pygame.font.Font(None, 24).render(f"Оружие: {player.weapon_names[player.weapon]} [Q]", True,
                                                    TEXT_COLOR)
    screen.blit(weapon_text, (20, 60))


def draw_background(screen, theme, camera_offset, WIDTH, HEIGHT):
    if theme == "castle":
        screen.fill((35, 30, 45))
    elif theme == "roof":
        screen.fill((30, 35, 50))
        for i in range(30):
            star_x = (i * 137 + camera_offset // 3) % WIDTH
            star_y = (i * 73) % 200
            pygame.draw.circle(screen, (200, 200, 220), (star_x, star_y), 2)
    else:  # dungeon
        screen.fill((20, 18, 25))
