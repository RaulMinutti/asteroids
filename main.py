import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_TURN_SPEED, PLAYER_SPEED
from logger import log_state
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from logger import log_event
import sys
from shot import Shot


def main():
    pygame.init()
    pygame.font.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    title_font = pygame.font.SysFont("granix", 72)
    small_font = pygame.font.SysFont("arial", 28, bold=True)

    game_over = False


    # Load and scale the background image once
    bg_image = pygame.image.load("Shokudo2.png").convert_alpha()
    background = pygame.transform.scale(
        bg_image, (SCREEN_WIDTH, SCREEN_HEIGHT)
    )
    
    clock = pygame.time.Clock()
    dt = 0.0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    asteroid = AsteroidField()
    shots = pygame.sprite.Group()
    Shot.containers = (shots, drawable, updatable)



    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            if game_over and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    main()
                    return
                elif event.key == pygame.K_q:
                    return

        # Normal game updates (only if NOT game over)
        if not game_over:
            updatable.update(dt)

            for asteroid in asteroids:
                if asteroid.collides_with(player):
                    log_event("player_hit")
                    game_over = True

                for shot in shots:
                    if asteroid.collides_with(shot):
                        log_event("asteroid_shot")
                        shot.kill()
                        asteroid.split()

        # Drawing section
        if game_over:
            # 1. Fill screen with black
            screen.fill((0, 0, 0))

            # 2. Render only the GAME OVER text
            game_over_surf = title_font.render(
                "GAME OVER", True, (255, 50, 50)
            )
            go_rect = game_over_surf.get_rect(
                center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
            )

            # 3. Draw text to screen
            screen.blit(game_over_surf, go_rect)
            restart_surf = small_font.render(
                "Raul Minutti (2026)    Press 'R' to Retry or 'Q' to Quit", True, (50, 255, 50)
            )
            re_rect = restart_surf.get_rect(
                center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 50)
            )
            screen.blit(restart_surf, re_rect)
        else:
            # Normal gameplay drawing
            screen.blit(background, (0, 0))
            for obj in drawable:
                obj.draw(screen)

        pygame.display.flip()
        dt = clock.tick(60) / 1000
        

    

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
