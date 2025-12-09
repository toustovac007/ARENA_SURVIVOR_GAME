import pygame as pg
from entities.player import Player
from systems.spawner import Spawner
from settings import WIDTH, HEIGHT, FPS, BG_COLOR


class Game:
    def __init__(self):
        self.screen = pg.display.set_mode((WIDTH, HEIGHT))
        pg.display.set_caption('Game Arena')
        self.clock = pg.time.Clock()

        #  Inicializace skupiny objektů
        self.all_sprites = pg.sprite.Group()

        #  Vytvoření objektu hráče
        self.player = Player(game=self, pos=(WIDTH / 2, HEIGHT / 2))
        self.all_sprites.add(self.player)

        #  Inicializace systému vytváření nepřátel
        self.enemies = pg.sprite.Group()
        self.spawner = Spawner(self)

        # INICIALIZACE skupiny nábojů
        self.bullets = pg.sprite.Group()

        # Stav hry
        self.running = True
        self.score = 0

    def run(self):
        while self.running:
            dt = self.clock.tick(FPS) / 1000
            self.handle_events()
            self.update(dt)
            self.draw()

    def handle_events(self):
        for event in pg.event.get():
            if event.type == pg.QUIT:
                self.running = False

            if event.type == pg.MOUSEBUTTONDOWN:
                self.player.shoot()

    def update(self, dt):
        self.all_sprites.update(dt)
        self.spawner.update(dt)

        for bullet in self.bullets:
            hits = pg.sprite.spritecollide(bullet, self.enemies, True)
            if hits:
                bullet.kill()  # Zničení projektilu
                #self.score += len(hits)  # Přičtení bodů za každého zabitého nepřítele

            # Detekce kolize nepřátel s hráčem (game over)
        if pg.sprite.spritecollide(self.player, self.enemies, False):
            self.running = False

    def draw(self):
        self.screen.fill(BG_COLOR)
        self.all_sprites.draw(self.screen)
        pg.display.flip()