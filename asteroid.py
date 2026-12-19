import pygame
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS 
from circleshape import CircleShape
from logger import log_event
import random
import pygame


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

        # Load image and scale it to twice the radius (width and height)
        image = pygame.image.load("Burgerito.png").convert_alpha()
        diameter = int(radius * 2)
        self.image = pygame.transform.scale(image, (diameter, diameter))

    def draw(self, screen):
        # Center the image over self.position
        rect = self.image.get_rect(center=(self.position.x, self.position.y))
        screen.blit(self.image, rect)
        

    def update(self, dt: float):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20,50)
            vec1 = self.velocity.rotate(angle)
            vec2 = self.velocity.rotate((angle*-1))
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            a1=Asteroid(self.position.x, self.position.y, new_radius)
            a2=Asteroid(self.position.x, self.position.y, new_radius)
            a1.velocity = (vec1 * 1.2)
            a2.velocity = (vec2 * 1.2)
            






