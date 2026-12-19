from circleshape import CircleShape 
from constants import PLAYER_RADIUS , LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOOT_SPEED, PLAYER_SHOOT_COOLDOWN_SECONDS
import pygame 
from shot import Shot
import pygame
from circleshape import CircleShape
from constants import PLAYER_RADIUS


class Player(CircleShape):
    def __init__(self, x, y):
        # If you want collision to stay normal size, keep PLAYER_RADIUS here:
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shoot_timer = 0

        raw_image = pygame.image.load("Pizzi.png").convert_alpha()

        # SCALE SIZE: Adjust the multiplier (e.g., 2.5 or 3.0) to make it as big as you want
        scale_factor = 6
        size = int(self.radius * scale_factor)
        self.original_image = pygame.transform.scale(raw_image, (size, size))

    def draw(self, screen):
        # 1. Negative rotation (-self.rotation) because Pygame rotates counter-clockwise
        # 2. Add an offset if your triangle image naturally faces UP instead of DOWN:
        #    - If it's pointing backwards, add or subtract 180: (-self.rotation + 180)
        #    - If it's pointing sideways, add or subtract 90: (-self.rotation + 90)
        rotated_image = pygame.transform.rotate(
            self.original_image, -self.rotation
        )

        # Re-center the rotated surface on the player's position
        rect = rotated_image.get_rect(
            center=(self.position.x, self.position.y)
        )

        screen.blit(rotated_image, rect)
    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt
    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            self.shoot_timer -= dt
            self.shoot()
        if keys[pygame.K_s]:
            self.move(dt)
        if keys[pygame.K_w]:
            self.move(dt*-1)
        if keys[pygame.K_a]:
            self.rotate(dt*-1)
        if keys[pygame.K_d]:
            self.rotate(dt)
    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector
    def shoot(self):
        if self.shoot_timer > 0:
            return
        else:
            self.shoot_timer = PLAYER_SHOOT_COOLDOWN_SECONDS
        shot = Shot(self.position.x, self.position.y)
        shot.velocity =  -pygame.Vector2(0, 1)
        shot.velocity = shot.velocity.rotate(self.rotation) * PLAYER_SHOOT_SPEED


