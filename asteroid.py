import pygame
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS 
from circleshape import CircleShape
from logger import log_event
import random
class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
        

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
            






