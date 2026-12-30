import pygame


class Player:
    
    ### Main Functions ###
    def __init__(self, x, y, image):
        self.image = image
        self.x = x
        self.y = y

        self.gravity = 0.8
        self.velocity_x = 0
        self.velocity_y = 0
        self.is_airborne = True

        self.rect = self.image.get_rect(topleft=(x, y))

    def update(self, tilemap):
        self.update_physics(tilemap)
        
        press_keys = pygame.key.get_just_pressed()
        
        if press_keys[pygame.K_g]:
            print(f"{self.x}, {self.y}")
            
    def draw(self, screen, camera_x, camera_y):
        screen.blit(self.image, (self.rect.x - camera_x, self.rect.y - camera_y))
            
    ### Physics Functions ###
    
    def update_physics(self, tilemap):
        self.update_position()
        self.update_collisions(tilemap)
        self.update_velocity()
    
    def update_position(self):
        self.x += self.velocity_x
        self.y += self.velocity_y
        
    def update_velocity(self):
        self.velocity_y += self.gravity
        
        hold_keys = pygame.key.get_pressed()
        
        # Horizontal movement
        self.velocity_x = 0
        
        if hold_keys[pygame.K_a]:
            self.velocity_x -= 8
        
        if hold_keys[pygame.K_d]:
            self.velocity_x += 8
        
        # Jumping
        if hold_keys[pygame.K_SPACE] and not self.is_airborne:
            self.velocity_y = -15
            self.is_airborne = True
            
    def update_collisions(self, tilemap):
        # Horizontal collision
        self.rect.x = round(self.x)

        for tile in tilemap.get_collisions(self.rect):

            if self.velocity_x > 0:
                self.rect.right = tile.left
            elif self.velocity_x < 0:
                self.rect.left = tile.right

            self.x = self.rect.x

        # Vertical collision
        self.rect.y = round(self.y)

        self.is_airborne = True

        for tile in tilemap.get_collisions(self.rect):

            if self.velocity_y > 0:
                self.rect.bottom = tile.top
                self.is_airborne = False

            elif self.velocity_y < 0:
                self.rect.top = tile.bottom

            self.velocity_y = 0
            self.y = self.rect.y
        
    ### Animation Functions ###
    
    pass