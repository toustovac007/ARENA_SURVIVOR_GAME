import pygame as pg

from entities.bullet import Bullet
from entities.entity import Entity
from settings import *


class Player(Entity):
    def __init__(self, game, pos):
        super().__init__(game, pos, size=PLAYER_SIZE, color=PLAYER_COLOR)
        self.speed = PLAYER_SPEED

    def update(self, dt):
        keys = pg.key.get_pressed()
        vel = pg.Vector2(0, 0)

        if keys[pg.K_a]:
            vel.x = -1
        if keys[pg.K_d]:
            vel.x = 1
        if keys[pg.K_w]:
            vel.y = -1
        if keys[pg.K_s]:
            vel.y = 1

        if vel.length() > 0:
           vel = vel.normalize()

        self.pos += vel * dt * self.speed
        self.rect.center = self.pos

        half_width = self.rect.width / 2
        half_height = self.rect.height / 2

        self.pos.x = max(half_width, min(self.pos.x, WIDTH - half_width))
        self.pos.y = max(half_height, min(self.pos.y, HEIGHT - half_height))

    def shoot(self):
        mouse_pos = pg.Vector2(pg.mouse.get_pos())

        direction = mouse_pos - self.pos

        if direction.length() > 0:
            direction = direction.normalize()

        bullet = Bullet(self.game, self.pos, direction)
        self.game.bullets.add(bullet)
        self.game.all_sprites.add(bullet)