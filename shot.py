import pygame
from circleshape import CircleShape
from constants import SHOT_RADIUS


class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)
        self.velocity = pygame.Vector2(0, 0)

        # Keep the unrotated original image
        raw_image = pygame.image.load("Palomax.png").convert_alpha()
        diameter = int(self.radius * 8)
        self.original_image = pygame.transform.scale(
            raw_image, (diameter, diameter)
        )

    def draw(self, screen):
        # Calculate angle of travel (if moving)
        if self.velocity.length() > 0:
            # angle_to(Vector2(0, -1)) calculates angle relative to "up"
            angle = pygame.Vector2(0, -1).angle_to(self.velocity)
            rotated_image = pygame.transform.rotate(self.original_image, -angle)
        else:
            rotated_image = self.original_image

        rect = rotated_image.get_rect(
            center=(self.position.x, self.position.y)
        )
        screen.blit(rotated_image, rect)

    def update(self, dt):
        self.position += self.velocity * dt