import pygame as pg
from entities.entity import Entity
from settings import *


class Bullet(Entity):
    def __init__(self, game, pos, direction):
        super().__init__(game, pos, size=BULLET_SIZE, color=BULLET_COLOR)
        self.direction = direction
        self.timer = 0

    def update(self, dt):
        self.pos += self.direction * BULLET_SPEED * dt
        self.rect.center = self.pos

        self.timer += dt
        if self.timer >= BULLET_LIFETIME:
            self.kill()

