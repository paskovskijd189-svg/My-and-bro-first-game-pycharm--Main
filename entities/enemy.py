import pygame
import random
from config import ENEMY_COLOR, ENEMY_ARCHER_COLOR, ENEMY_TANK_COLOR, ARROW_COLOR


class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y, enemy_type="warrior"):
        super().__init__()
        self.enemy_type = enemy_type

        if enemy_type == "warrior":
            self.rect = pygame.Rect(x, y, 35, 50)
            self.color = ENEMY_COLOR
            self.vel_x = random.choice([-2, 2])
            self.health = 100
            self.damage = 10
        elif enemy_type == "archer":
            self.rect = pygame.Rect(x, y, 30, 45)
            self.color = ENEMY_ARCHER_COLOR
            self.vel_x = random.choice([-1.5, 1.5])
            self.health = 100
            self.damage = 15
            self.shoot_cooldown = 0
        elif enemy_type == "tank":
            self.rect = pygame.Rect(x, y, 45, 60)
            self.color = ENEMY_TANK_COLOR
            self.vel_x = random.choice([-1, 1])
            self.health = 100
            self.damage = 20

        self.vel_y = 0
        self.max_health = self.health
        self.attack_cooldown = 0

    def update(self, platforms, player, projectiles, obstacles):
        if self.enemy_type == "archer":
            if abs(self.rect.centerx - player.rect.centerx) < 200:
                if self.rect.centerx < player.rect.centerx:
                    self.vel_x = -2
                else:
                    self.vel_x = 2
            elif abs(self.rect.centerx - player.rect.centerx) < 400:
                self.vel_x = 0
                if self.shoot_cooldown == 0:
                    direction = 1 if player.rect.centerx > self.rect.centerx else -1
                    from entities.projectile import Projectile
                    projectile = Projectile(self.rect.centerx, self.rect.centery, direction, self.damage, ARROW_COLOR,
                                            "arrow")
                    projectiles.add(projectile)
                    self.shoot_cooldown = 90

            if self.shoot_cooldown > 0:
                self.shoot_cooldown -= 1
        else:
            if abs(self.rect.centerx - player.rect.centerx) < 400:
                if self.rect.centerx < player.rect.centerx:
                    self.vel_x = abs(self.vel_x)
                else:
                    self.vel_x = -abs(self.vel_x)

        self.vel_y += 0.8
        if self.vel_y > 20:
            self.vel_y = 20

        self.rect.x += self.vel_x
        self.rect.y += self.vel_y

        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if self.vel_y > 0:
                    self.rect.bottom = platform.rect.top
                    self.vel_y = 0

        if self.enemy_type != "archer":
            if self.rect.colliderect(player.rect) and self.attack_cooldown == 0:
                player.take_damage(self.damage)
                self.attack_cooldown = 60

        if self.attack_cooldown > 0:
            self.attack_cooldown -= 1

    def take_damage(self, damage):
        self.health -= damage
        if self.health <= 0:
            self.kill()

    def draw(self, screen, camera_offset):
        x = self.rect.x - camera_offset
        y = self.rect.y
        pygame.draw.rect(screen, self.color, (x, y, self.rect.width, self.rect.height))

        health_bar_width = self.rect.width
        health_percentage = self.health / self.max_health
        pygame.draw.rect(screen, (100, 50, 50), (x, y - 10, health_bar_width, 5))
        pygame.draw.rect(screen, (200, 80, 80), (x, y - 10, health_bar_width * health_percentage, 5))
