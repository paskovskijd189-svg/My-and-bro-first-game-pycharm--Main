import pygame
import math
from entities.projectile import Projectile, ProjectileDirectional
from config import SWORD_COLOR, SPEAR_COLOR, BOW_COLOR, STAFF_COLOR, FIREBALL_COLOR


class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.rect = pygame.Rect(x, y, 40, 60)
        self.vel_x = 0
        self.vel_y = 0
        self.speed = 6
        self.jump_power = 15
        self.on_ground = False
        self.health = 100
        self.max_health = 100

        self.weapon = 0
        self.weapon_names = ["Меч", "Копьё", "Лук", "Магия"]
        self.attack_cooldown = 0
        self.attack_animation = 0
        self.attack_range = 60
        self.facing_right = True

    def update(self, platforms, obstacles, mouse_pos, camera_offset):
        keys = pygame.key.get_pressed()

        if mouse_pos:
            world_mouse_x = mouse_pos[0] + camera_offset
            if world_mouse_x > self.rect.centerx:
                self.facing_right = True
            else:
                self.facing_right = False

        self.vel_x = 0
        if keys[pygame.K_a]:
            self.vel_x = -self.speed
        if keys[pygame.K_d]:
            self.vel_x = self.speed

        if keys[pygame.K_w] and self.on_ground:
            self.vel_y = -self.jump_power
            self.on_ground = False

        self.vel_y += 0.8
        if self.vel_y > 20:
            self.vel_y = 20

        self.rect.x += self.vel_x
        self.check_collision_x(platforms, obstacles)
        self.rect.y += self.vel_y
        self.check_collision_y(platforms, obstacles)

        if self.attack_cooldown > 0:
            self.attack_cooldown -= 1
        if self.attack_animation > 0:
            self.attack_animation -= 1

    def check_collision_x(self, platforms, obstacles):
        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if self.vel_x > 0:
                    self.rect.right = platform.rect.left
                elif self.vel_x < 0:
                    self.rect.left = platform.rect.right
        for obstacle in obstacles:
            if obstacle.obstacle_type == "wall" and self.rect.colliderect(obstacle.rect):
                if self.vel_x > 0:
                    self.rect.right = obstacle.rect.left
                elif self.vel_x < 0:
                    self.rect.left = obstacle.rect.right

    def check_collision_y(self, platforms, obstacles):
        self.on_ground = False
        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if self.vel_y > 0:
                    self.rect.bottom = platform.rect.top
                    self.vel_y = 0
                    self.on_ground = True
                elif self.vel_y < 0:
                    self.rect.top = platform.rect.bottom
                    self.vel_y = 0
        for obstacle in obstacles:
            if obstacle.obstacle_type == "wall" and self.rect.colliderect(obstacle.rect):
                if self.vel_y > 0:
                    self.rect.bottom = obstacle.rect.top
                    self.vel_y = 0
                    self.on_ground = True
                elif self.vel_y < 0:
                    self.rect.top = obstacle.rect.bottom
                    self.vel_y = 0

    def attack(self, enemies, projectiles, mouse_pos, camera_offset):
        if self.attack_cooldown > 0:
            return
        self.attack_animation = 15

        world_mouse_x = mouse_pos[0] + camera_offset
        world_mouse_y = mouse_pos[1]
        dx = world_mouse_x - self.rect.centerx
        dy = world_mouse_y - self.rect.centery
        distance = math.sqrt(dx ** 2 + dy ** 2)
        if distance > 0:
            dir_x = dx / distance
            dir_y = dy / distance
        else:
            dir_x = 1 if self.facing_right else -1
            dir_y = 0

        if self.weapon == 0:
            self.melee_attack(enemies, 100, 50)
            self.attack_cooldown = 20
        elif self.weapon == 1:
            self.melee_attack(enemies, 100, 80)
            self.attack_cooldown = 35
        elif self.weapon == 2:
            self.ranged_attack_directional(projectiles, 100, (140, 120, 100), "arrow", dir_x, dir_y)
            self.attack_cooldown = 25
        elif self.weapon == 3:
            self.ranged_attack_directional(projectiles, 100, (200, 100, 50), "fireball", dir_x, dir_y)
            self.attack_cooldown = 30

    def melee_attack(self, enemies, damage, attack_range):
        for enemy in enemies:
            dist = abs(self.rect.centerx - enemy.rect.centerx)
            if dist < attack_range and abs(self.rect.centery - enemy.rect.centery) < 50:
                if (self.facing_right and enemy.rect.centerx > self.rect.centerx) or \
                        (not self.facing_right and enemy.rect.centerx < self.rect.centerx):
                    enemy.take_damage(damage)

    def ranged_attack_directional(self, projectiles, damage, color, proj_type, dir_x, dir_y):
        projectile = ProjectileDirectional(self.rect.centerx, self.rect.centery, dir_x, dir_y, damage, color, proj_type)
        projectiles.add(projectile)

    def take_damage(self, damage):
        self.health -= damage
        if self.health < 0:
            self.health = 0

    def switch_weapon(self):
        self.weapon = (self.weapon + 1) % 4

    def draw(self, screen, camera_offset):
        x = self.rect.x - camera_offset
        y = self.rect.y
        body_color = (100, 120, 160)
        pygame.draw.rect(screen, body_color, (x + 12, y + 15, 16, 25))
        head_color = (130, 145, 170)
        pygame.draw.circle(screen, head_color, (x + 20, y + 10), 8)
        leg_color = (80, 95, 130)
        pygame.draw.rect(screen, leg_color, (x + 14, y + 40, 6, 20))
        pygame.draw.rect(screen, leg_color, (x + 20, y + 40, 6, 20))
        self.draw_weapon(screen, x, y)

    def draw_weapon(self, screen, x, y):
        # Рабочий метод, оружие всегда видно
        arm_color = (110, 125, 150)
        angle_offset = -30 * (self.attack_animation / 15) if self.attack_animation > 0 else 0

        if self.facing_right:
            arm_end_x = x + 28 + int(15 * math.cos(math.radians(angle_offset)))
            arm_end_y = y + 25 + int(15 * math.sin(math.radians(angle_offset)))
            pygame.draw.line(screen, arm_color, (x + 28, y + 25), (arm_end_x, arm_end_y), 4)
            if self.weapon == 0:
                handle_end_x = arm_end_x + 15
                handle_end_y = arm_end_y
                blade_end_x = handle_end_x + 30
                blade_end_y = handle_end_y
                pygame.draw.line(screen, (100, 80, 60), (arm_end_x, arm_end_y), (handle_end_x, handle_end_y), 3)
                pygame.draw.line(screen, SWORD_COLOR, (handle_end_x, handle_end_y), (blade_end_x, blade_end_y), 5)
            elif self.weapon == 1:
                spear_end_x = arm_end_x + 50
                spear_end_y = arm_end_y
                pygame.draw.line(screen, SPEAR_COLOR, (arm_end_x, arm_end_y), (spear_end_x, spear_end_y), 4)
            elif self.weapon == 2:
                bow_x = arm_end_x + 10
                bow_y = arm_end_y
                pygame.draw.arc(screen, BOW_COLOR, (bow_x - 10, bow_y - 20, 20, 40), 0.5, 5.78, 3)
            elif self.weapon == 3:
                staff_end_x = arm_end_x + 35
                staff_end_y = arm_end_y
                pygame.draw.line(screen, STAFF_COLOR, (arm_end_x, arm_end_y), (staff_end_x, staff_end_y), 4)
                orb_size = 8 + (3 if self.attack_animation > 0 else 0)
                pygame.draw.circle(screen, FIREBALL_COLOR, (staff_end_x, staff_end_y), orb_size)
                pygame.draw.circle(screen, (255, 150, 80), (staff_end_x, staff_end_y), orb_size - 3)
            pygame.draw.line(screen, arm_color, (x + 12, y + 25), (x + 8, y + 35), 4)
        else:
            arm_end_x = x + 12 - int(15 * math.cos(math.radians(angle_offset)))
            arm_end_y = y + 25 + int(15 * math.sin(math.radians(angle_offset)))
            pygame.draw.line(screen, arm_color, (x + 12, y + 25), (arm_end_x, arm_end_y), 4)
            if self.weapon == 0:
                handle_end_x = arm_end_x - 15
                handle_end_y = arm_end_y
                blade_end_x = handle_end_x - 30
                blade_end_y = handle_end_y
                pygame.draw.line(screen, (100, 80, 60), (arm_end_x, arm_end_y), (handle_end_x, handle_end_y), 3)
                pygame.draw.line(screen, SWORD_COLOR, (handle_end_x, handle_end_y), (blade_end_x, blade_end_y), 5)
            elif self.weapon == 1:
                spear_end_x = arm_end_x - 50
                spear_end_y = arm_end_y
                pygame.draw.line(screen, SPEAR_COLOR, (arm_end_x, arm_end_y), (spear_end_x, spear_end_y), 4)
            elif self.weapon == 2:
                bow_x = arm_end_x - 20
                bow_y = arm_end_y
                pygame.draw.arc(screen, BOW_COLOR, (bow_x, bow_y - 20, 20, 40), 0.5, 5.78, 3)
            elif self.weapon == 3:
                staff_end_x = arm_end_x - 35
                staff_end_y = arm_end_y
                pygame.draw.line(screen, STAFF_COLOR, (arm_end_x, arm_end_y), (staff_end_x, staff_end_y), 4)
                orb_size = 8 + (3 if self.attack_animation > 0 else 0)
                pygame.draw.circle(screen, FIREBALL_COLOR, (staff_end_x, staff_end_y), orb_size)
                pygame.draw.circle(screen, (255, 150, 80), (staff_end_x, staff_end_y), orb_size - 3)
            pygame.draw.line(screen, arm_color, (x + 28, y + 25), (x + 32, y + 35), 4)
