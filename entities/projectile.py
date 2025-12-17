import pygame
import math


class ProjectileDirectional(pygame.sprite.Sprite):
    def __init__(self, x, y, dir_x, dir_y, damage, color, proj_type):
        super().__init__()
        self.proj_type = proj_type
        self.rect = pygame.Rect(x, y, 15, 15)
        speed = 12
        self.vel_x = speed * dir_x
        self.vel_y = speed * dir_y
        self.damage = damage
        self.color = color
        self.lifetime = 150
        self.dir_x = dir_x
        self.dir_y = dir_y

    def update(self, enemies, obstacles):
        self.rect.x += self.vel_x
        self.rect.y += self.vel_y
        self.lifetime -= 1

        if self.lifetime <= 0:
            self.kill()
            return

        # Проверка столкновения с препятствиями
        for obstacle in obstacles:
            if obstacle.obstacle_type == "wall" and self.rect.colliderect(obstacle.rect):
                self.kill()
                return

        # Проверка столкновения с врагами
        for enemy in enemies:
            if self.rect.colliderect(enemy.rect):
                enemy.take_damage(self.damage)
                self.kill()
                break

    def draw(self, screen, camera_offset):
        x = self.rect.x - camera_offset
        y = self.rect.y

        if self.proj_type == "fireball":
            pygame.draw.circle(screen, self.color, (x + 7, y + 7), 8)
            pygame.draw.circle(screen, (255, 150, 80), (x + 7, y + 7), 5)
        else:
            angle = math.atan2(self.dir_y, self.dir_x)
            end_x = x + int(15 * math.cos(angle))
            end_y = y + 7 + int(15 * math.sin(angle))
            pygame.draw.line(screen, self.color, (x, y + 7), (end_x, end_y), 3)


class Projectile(pygame.sprite.Sprite):
    def __init__(self, x, y, direction, damage, color, proj_type):
        super().__init__()
        self.proj_type = proj_type
        self.rect = pygame.Rect(x, y, 15, 8)
        self.vel_x = 10 * direction
        self.damage = damage
        self.color = color
        self.lifetime = 150
        self.direction = direction

    def update(self, enemies, obstacles):
        self.rect.x += self.vel_x
        self.lifetime -= 1

        if self.lifetime <= 0:
            self.kill()
            return

        for obstacle in obstacles:
            if obstacle.obstacle_type == "wall" and self.rect.colliderect(obstacle.rect):
                self.kill()
                return

        for enemy in enemies:
            if self.rect.colliderect(enemy.rect):
                enemy.take_damage(self.damage)
                self.kill()
                break

    def draw(self, screen, camera_offset):
        x = self.rect.x - camera_offset
        y = self.rect.y

        end_x = x + (15 if self.direction > 0 else 0)
        pygame.draw.line(screen, self.color, (x, y + 4), (end_x, y + 4), 3)
