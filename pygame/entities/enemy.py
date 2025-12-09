import pygame as pg
from entities.entity import  Entity
from settings import *

class Enemy(Entity):
    def __init__(self, game, pos):
        super().__init__(game, pos, color=ENEMY_COLOR, size=ENEMY_SIZE)

    def update(self, dt):
        direction = self.game.player.pos - self.pos

        if direction.length() > 0:
            direction = direction.normalize()

        self.pos += direction * dt * ENEMY_SPEED
        self.rect.center = self.pos


