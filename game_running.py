
import pygame
from village import Village


class GameRunning:
    ### Main Functions ###
    
    def __init__(self, level):
        self.camera_zoom = 1.5

        self.world_surface = pygame.Surface((
            int(1000 / self.camera_zoom),
            int(1000 / self.camera_zoom)
        ))

        self.level = level
        
        self.village = Village(
            self.world_surface.get_width(),
            self.world_surface.get_height()
        )

    def update(self):
        if self.level == "village":
            self.village.update()

    def draw(self, screen):
        self.update_zoom()
        self.world_surface.fill((0, 0, 0))

        if self.level == "village":
            self.village.draw(self.world_surface)

        zoomed_surface = pygame.transform.scale(
            self.world_surface,
            screen.get_size()
        )

        screen.blit(zoomed_surface, (0, 0))
        
    ### Camera Functions ###

    def update_camera(self):
        if self.level == "village":
            self.village.update_camera()
            
    def update_zoom(self):
        if self.level == "village":
            if self.village.location == "house_1":
                self.camera_zoom = 2.0
            else:
                self.camera_zoom = 1.5

        self.world_surface = pygame.Surface((
            int(1000 / self.camera_zoom),
            int(1000 / self.camera_zoom)
        ))

        self.village.viewport_width = self.world_surface.get_width()
        self.village.viewport_height = self.world_surface.get_height()
