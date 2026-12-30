
import pygame
from player import Player
from tilemap import TileMap


class Village:

    def __init__(self, viewport_width, viewport_height):
        self.camera_x = 0.0
        self.camera_y = 0.0

        self.viewport_width = viewport_width
        self.viewport_height = viewport_height

        self.location = "main_street"
        self.inside = False

        self.player = Player(50, 50, pygame.Surface((32, 32)))
        self.player.image.fill((255, 255, 0))

        self.camera_speed = 0.08
        self.scroll_zone_x = 600

        self.main_street = TileMap("levels/village/main_street.tmj")
        self.house_1 = TileMap("levels/village/house_1.tmj")

    def update(self):
        if self.location == "main_street":
            self.player.update(self.main_street)
            self.update_camera()
            self.check_for_doors(self.main_street)

        elif self.location == "house_1":
            self.player.update(self.house_1)
            self.update_camera()
            self.check_for_doors(self.house_1)

    def draw(self, screen):
        if self.location == "main_street":
            self.main_street.draw(screen, self.camera_x, self.camera_y)
            self.player.draw(screen, self.camera_x, self.camera_y)

        elif self.location == "house_1":
            self.house_1.draw(screen, self.camera_x, self.camera_y)
            self.player.draw(screen, self.camera_x, self.camera_y)

    def update_camera(self):
        if self.location == "main_street":
            target_x = max(0, self.player.rect.centerx - self.viewport_width / 2)
            target_y = max(0, self.player.rect.centery - self.viewport_height / 2)

        elif self.location == "house_1":
            target_x = self.player.rect.centerx - self.viewport_width / 2
            target_y = self.player.rect.centery - self.viewport_height / 2
        
        self.camera_x += (target_x - self.camera_x) * self.camera_speed
        self.camera_y += (target_y - self.camera_y) * self.camera_speed
            
        

    def check_for_doors(self, current_location):
        hold_keys = pygame.key.get_pressed()

        for door in current_location.doors:
            if self.player.rect.colliderect(door["rect"]):
                if hold_keys[pygame.K_e]:
                    self.change_location(door["name"])
                    self.player.x = 50
                    self.player.y = 50

    def change_location(self, new_location):
        self.location = new_location