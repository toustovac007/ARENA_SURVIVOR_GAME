import random
from entities import *
from entities.entity import Entity
from entities.enemy import Enemy
from settings import *

class Spawner(Entity):
    def __init__(self, game):
        self.game=game
        self.timer = 0

    def update(self, dt):
        self.timer += dt
        if self.timer > SPAWN_INTERVAL:
            self.timer = 0
            self.spawn_enemy()

    def spawn_enemy(self):
        side = random.choice(["top","right", "bottom", "left"]);
        if side == "top":
            pos = (random.randint(0,WIDTH),0)

        elif side == "right":
            pos = (0,random.randint(0,HEIGHT))

        elif side == "bottom":
            pos = (random.randint(0,WIDTH),HEIGHT)

        elif side == "left":
            pos = (WIDTH, random.randint(0,HEIGHT))

        enemy = Enemy(self.game, pos)
        self.game.enemies.add(enemy)
        self.game.all_sprites.add(enemy)

